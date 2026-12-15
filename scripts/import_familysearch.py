#!/usr/bin/env python3
"""Build Rodolfo's text tree and website records from the transcribed profiles.

Offline only: this does not access or edit FamilySearch. Original spellings,
approximate dates, and standardized values remain in the source JSONL for audit.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path
from family_research import raw_archive, personal_notes

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'docs/familysearch-rodolfo-vassallo.jsonl'
TEXT = ROOT / 'docs/familysearch-rodolfo-vassallo.txt'
EDITS = ROOT / 'docs/familysearch-rodolfo-vassallo-edits.json'
MONTHS = {}
for number, names in enumerate([
    'january jan enero gennaio', 'february feb febrero febbraio',
    'march mar marzo', 'april apr abril aprile', 'may mayo maggio',
    'june jun junio giugno', 'july jul julio luglio', 'august aug agosto',
    'september sep sept septiembre settembre', 'october oct octubre ottobre',
    'november nov noviembre novembre', 'december dec diciembre dicembre',
], 1):
    MONTHS.update(dict.fromkeys(names.split(), number))


def exact_date(value):
    """Preserve the stated precision; never turn an estimate into an exact year."""
    value = value.strip().lower()
    if not value or re.search(r'aprox|approx|about|circa|\bca\.|\bc\.|estimat|estimad|antes|despu[eé]s|before|after|between|entre', value):
        return None
    if re.fullmatch(r'\d{4}', value):
        date(int(value), 1, 1)
        return value
    if re.fullmatch(r'\d{1,2}/\d{1,2}/\d{4}', value):
        day, month, year = map(int, value.split('/'))
        return date(year, month, day).isoformat()
    value = re.sub(r'\s+de\s+', ' ', value)
    match = re.fullmatch(r'(?:(\d{1,2}) )?([a-z]+) (\d{4})', value)
    if match and match[2] in MONTHS:
        day, month, year = int(match[1] or 1), MONTHS[match[2]], int(match[3])
        result = date(year, month, day).isoformat()
        return result if match[1] else result[:7]
    raise ValueError(f'Unrecognized date; review the source rather than guessing: {value!r}')


def local_id(source_id):
    return 'rodolfo' if source_id == 'GG5D-PC3' else 'fs-' + source_id.lower()


def birth_place(profile):
    raw = profile['birthPlace'].strip()
    if not raw:
        return {}
    country_names = {'argentina': 'AR', 'italia': 'IT', 'italy': 'IT'}
    parts = [part.strip() for part in raw.split(',') if part.strip()]
    country = country_names.get(parts[-1].lower())
    if country:
        parts.pop()
    else:
        country = country_names.get(profile['birthPlaceStandard'].split(',')[-1].strip().lower())
    assert country, f'Review the birth country of {profile["id"]}'
    result = {'birthCountry': country}
    if parts:
        result['birthPlace'] = ', '.join(parts)
    return result


def make_person(profile, edits):
    result = {'name': profile['name'], **birth_place(profile), 'familysearchId': profile['id']}
    # Countries supplied by the family are editorial facts, separate from the source.
    result['birthCountry'] = edits['birthCountryOverrides'].get(profile['id'], result.get('birthCountry', edits['missingBirthCountry']))
    for event in ('birth', 'death'):
        value = exact_date(profile[event])
        if value:
            result[event + 'Date'] = value
    for relation in ('mother', 'father'):
        if relation in profile:
            result[relation] = local_id(profile[relation])
    # Family corrections override the displayed values, not the archived source.
    result.update(edits.get('personOverrides', {}).get(profile['id'], {}))
    return result


def curate_people(people, root, edits):
    """Apply the family's display names and branch boundaries, then prune orphans."""
    people = {key: dict(person) for key, person in people.items()}
    for person in people.values():
        words = [word.capitalize() if word.isupper() else word for word in person['name'].split()]
        person['name'] = ' '.join(edits['nameWords'].get(word, word) for word in words)
        parents = [relation for relation in ('mother', 'father') if relation in person]
        source_id = person.get('familysearchId')
        if source_id in edits['stopAtProfiles']:
            keep = set()
        elif edits['requireCompleteParentPairs'] and parents and (len(parents) != 2 or any(len(people[person[relation]]['name'].split()) < 2 for relation in parents)):
            keep = set()
        else:
            keep = set(parents)
        for relation in set(parents) - keep:
            del person[relation]
    reached = set()

    def walk(key):
        if key in reached:
            return
        reached.add(key)
        for relation in ('mother', 'father'):
            if relation in people[key]:
                walk(people[key][relation])

    walk(root)
    return {key: person for key, person in people.items() if key in reached}


def display_date(value):
    if not value:
        return '?'
    return '/'.join(reversed(value.split('-')))


def text_tree(profiles, people, edits):
    selected = {key: person for key, person in people.items() if person.get('familysearchId') in profiles}

    def depth(key):
        return 1 + max((depth(selected[key][r]) for r in ('mother', 'father') if r in selected[key]), default=0)

    dates = [p['birthDate'] for p in selected.values() if p.get('birthDate')]
    lines = [
        'RAMA DE RODOLFO ALBERTO VASSALLO',
        'FamilySearch — consulta del 13 de diciembre de 2026',
        '',
        f'{len(selected)} personas: Rodolfo y {len(selected) - 1} antepasados directos; {depth("rodolfo")} generaciones',
        'contando a Rodolfo. Rama seleccionada por la familia a partir de las',
        f'46 fichas consultadas. El nacimiento preciso más antiguo incluido es de {min(dates)[:4]}.',
        '',
        'Criterios:',
        '- ? = dato no disponible o fecha aproximada omitida.',
        '- Se conserva la precisión disponible: año, mes/año o día/mes/año.',
        '- No se sustituyen nacimientos por bautismos ni se inventan apellidos.',
        '- Se corrigen mayúsculas y tildes en los nombres mostrados.',
        '- Se omiten parejas incompletas y su ascendencia. Se excluye a Francesco',
        '  Rodino y su ascendencia; esa línea termina en Bernardino Rodino.',
        '- Los países que faltaban fueron indicados por la familia: Italia,',
        '  salvo Elena Eyarche, nacida en Argentina. No se inventan localidades.',
        '- Los lugares conservan el texto de la ficha, salvo las correcciones',
        '  familiares documentadas más abajo, con espacios normalizados.',
        '- Se transcriben los datos y vínculos de FamilySearch; esta recopilación',
        '  no constituye una comprobación independiente de documentos históricos.',
        '- El archivo JSONL conserva las 46 fichas originales, incluidas las ramas',
        '  excluidas. El archivo -edits.json conserva las decisiones de la familia.',
        '',
        'Discrepancias para revisar:',
        '- Aquiles Miguel Vassallo (GZF5-FGF): la ficha de nacimiento dice día 24;',
        '  la fecha normalizada y el encabezado dicen 25. Se transcribe 24/09/1864.',
        '- Varias localidades tienen provincias distintas entre el texto original',
        '  y la normalización de FamilySearch. Se conserva el texto original salvo',
        '  las correcciones familiares documentadas a continuación.',
        '',
        'Correcciones aportadas por la familia:',
        *['- ' + note for note in edits.get('correctionNotes', [])],
        '',
        'ÁRBOL (cada nivel de sangría representa una generación)',
        '',
    ]

    def walk(source_id, depth=0, relation=''):
        profile, person = profiles[source_id], people[local_id(source_id)]
        indent = '  ' * depth
        country = {'AR': 'Argentina', 'IT': 'Italia'}.get(person.get('birthCountry'))
        place = ', '.join(filter(None, [person.get('birthPlace'), country])) or '?'
        lines.append(f'{indent}{relation}{person["name"]}')
        if person.get('birthDate') or person.get('deathDate'):
            lines.extend([
                f'{indent}  Nacimiento: {display_date(person.get("birthDate"))}',
                f'{indent}  Defunción: {display_date(person.get("deathDate"))}',
            ])
        lines.extend([
            f'{indent}  Lugar de nacimiento: {place}',
            f'{indent}  Perfil: https://www.familysearch.org/en/tree/person/details/{source_id}',
        ])
        if not any(r in person for r in ('father', 'mother')):
            lines.append(f'{indent}  Fin de la rama incluida.')
        lines.append('')
        for relation, label in [('father', 'Padre: '), ('mother', 'Madre: ')]:
            if relation in person:
                walk(people[person[relation]]['familysearchId'], depth + 1, label)

    walk('GG5D-PC3')
    return '\n'.join(lines)


def main():
    rows = [json.loads(line) for line in SOURCE.read_text().splitlines() if line.strip()]
    profiles = {row['id']: row for row in rows}
    assert len(profiles) == len(rows) == 46
    for profile in rows:
        for relation in ('father', 'mother'):
            assert relation not in profile or profile[relation] in profiles, 'Unvisited parent'
    edits = json.loads(EDITS.read_text())
    imported = {local_id(row['id']): make_person(row, edits) for row in rows}
    family_path = ROOT / 'data/family.json'
    family = json.loads(family_path.read_text())
    expected_people = dict(family['people'])
    expected_people.update(imported)
    expected_people = curate_people(expected_people, family['root'], edits)
    notes = personal_notes({key: p for key, p in expected_people.items() if p.get('familysearchId') in profiles})
    text = text_tree(profiles, expected_people, edits) + '\n' + notes + '\n' + raw_archive(profiles, expected_people)
    if '--check' in sys.argv:
        assert TEXT.read_text() == text, 'Text tree is out of sync with the transcription'
        assert family['people'] == expected_people, 'Website data is out of sync with the curated transcription'
        print('FamilySearch: text tree and website match the source and family edits.')
        return
    # Save the reviewable text tree before updating website data.
    TEXT.write_text(text)
    family['people'] = expected_people
    people_json = ',\n'.join('    ' + json.dumps(key) + ': ' + json.dumps(person, ensure_ascii=False) for key, person in family['people'].items())
    family_path.write_text('{\n  "root": ' + json.dumps(family['root']) + ',\n  "people": {\n' + people_json + '\n  }\n}\n')
    print(f'Saved {TEXT.name}; {sum(p.get("familysearchId") in profiles for p in expected_people.values())} of the 46 profiles retained.')


if __name__ == '__main__':
    main()
