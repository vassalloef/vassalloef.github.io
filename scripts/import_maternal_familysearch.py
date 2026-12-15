#!/usr/bin/env python3
"""Merge the maternal research with the family's original data, offline only."""
import copy
import json
import sys
from pathlib import Path

from family_research import raw_archive, personal_notes
from import_familysearch import curate_people, display_date, exact_date

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
SOURCE = DOCS / 'familysearch-maternal.jsonl'
ORIGINAL = DOCS / 'familysearch-maternal-original.json'
EDITS = DOCS / 'familysearch-maternal-edits.json'
TEXT = DOCS / 'familysearch-maternal.txt'
COUNTRIES = {'argentina': 'AR', 'uruguay': 'UY', 'italia': 'IT', 'italy': 'IT', 'españa': 'ES', 'spain': 'ES'}
COUNTRY_NAMES = {'AR': 'Argentina', 'UY': 'Uruguay', 'IT': 'Italia', 'ES': 'España', 'BE': 'Bélgica'}


def profile_id(link):
    return link.rstrip('/').rsplit('/', 1)[-1]


def source_id_to_local(source_id, edits):
    return edits['localIds'].get(source_id, 'fs-' + source_id.lower())


def source_birthplace(event):
    """Use written towns and a stated country, without inventing a missing place."""
    raw = [p.strip() for p in event['place'].split(',') if p.strip()]
    country = COUNTRIES.get(raw[-1].lower()) if raw else None
    if country:
        raw.pop()
    else:
        country = COUNTRIES.get(event['standardPlace'].split(',')[-1].strip().lower())
    if not country:
        assert not raw, f'Review the unknown country: {event}'
        return {}
    result = {'birthCountry': country}
    if raw:
        result['birthPlace'] = ', '.join(raw)
    return result


def selected_parents(profile, edits):
    choices = profile['parentCouples']
    if not choices:
        return []
    if profile['id'] in edits['parentCoupleChoices']:
        return choices[edits['parentCoupleChoices'][profile['id']]]
    # Singleton subsets are duplicate displays of the same known parent pair.
    full = {tuple(profile_id(p['url']) for p in pair): pair for pair in choices if len(pair) == 2}
    if len(full) == 1:
        return next(iter(full.values()))
    assert len(choices) == 1, f'Ambiguous parent couples require an explicit choice: {profile["id"]}'
    return choices[0]


def merge_person(profile, original, profiles, edits):
    source_id = profile['id']
    result = copy.deepcopy(original)
    result.setdefault('name', profile['name'])
    result['familysearchId'] = source_id
    place = source_birthplace(profile['birth'])
    if source_id not in edits['preserveBirthplaceProfiles']:
        if result.get('birthCountry') and place.get('birthCountry'):
            assert result['birthCountry'] == place['birthCountry'], f'Country conflict needs an explicit decision: {source_id}'
        result.update(place)
    # Countries supplied by the family remain separate from the raw transcription.
    if source_id in edits['birthCountryOverrides']:
        result['birthCountry'] = edits['birthCountryOverrides'][source_id]
    for event in ('birth', 'death'):
        parsed = exact_date(profile[event]['date'])
        if not parsed or event in edits['preserveDates'].get(source_id, []):
            continue
        old_year = result.get(event + 'Year')
        assert old_year is None or old_year == int(parsed[:4]), f'Date conflict needs an explicit decision: {source_id}'
        result.pop(event + 'Year', None)
        result[event + 'Date'] = parsed
    if source_id in edits['stopAtProfiles']:
        result.pop('father', None)
        result.pop('mother', None)
    else:
        parents = selected_parents(profile, edits)
        if parents:
            result.pop('father', None)
            result.pop('mother', None)
            for parent in parents:
                parent_id = profile_id(parent['url'])
                assert parent_id in profiles, f'Unvisited selected parent: {parent_id}'
                sex = profiles[parent_id]['sex']
                assert sex in ('Male', 'Female'), f'Review the parent relation: {parent_id}'
                relation = 'father' if sex == 'Male' else 'mother'
                assert relation not in result, f'Review duplicate parent relation: {source_id}'
                result[relation] = source_id_to_local(parent_id, edits)
        # A blank FamilySearch parent area does not erase family-supplied links.
    return result


def prepare(family, profiles, original, edits):
    additions = edits.get('additionalPeople', {})
    managed = set(original['people']) | {source_id_to_local(key, edits) for key in profiles} | set(additions)
    people = {key: copy.deepcopy(p) for key, p in family['people'].items() if key not in managed}
    people.update(copy.deepcopy(original['people']))
    for source_id, profile in profiles.items():
        key = source_id_to_local(source_id, edits)
        people[key] = merge_person(profile, original['people'].get(key, {}), profiles, edits)
    # Documentary ancestors without a FamilySearch profile retain stable local IDs.
    people.update(copy.deepcopy(additions))
    # Later documentary corrections take precedence over the archived tree snapshot.
    for key, changes in edits.get('personOverrides', {}).items():
        assert key in people, f'Correction for an unknown person: {key}'
        for event in ('birth', 'death'):
            if event + 'Date' in changes:
                people[key].pop(event + 'Year', None)
        people[key].update(changes)
    return curate_people(people, family['root'], edits)


def research_text(profiles, original, people, edits):
    maternal = set()

    def visit(key):
        if key in maternal:
            return
        maternal.add(key)
        for relation in ('father', 'mother'):
            if relation in people[key]:
                visit(people[key][relation])

    for key in original['roots']:
        visit(key)
    lines = [
        'ASCENDENCIA DE SILVIA ZAMPA Y OMAR HUGO LENTATI',
        'FamilySearch — consulta del 13 de diciembre de 2026',
        '',
        f'{len(profiles)} fichas consultadas; {len(maternal)} personas en las dos ramas',
        f'mostradas, incluidos Silvia y Omar; {len(maternal) - len(original["people"])} personas nuevas.',
        '',
        'ALCANCE Y CRITERIOS',
        'Se recorrieron los padres de las fichas identificadas hasta agotar los',
        'vínculos disponibles de las ramas admisibles. No se continuó por el enlace',
        'cronológicamente imposible de Luigi Codutti. Sus cuatro supuestos abuelos',
        'quedan anotados como enlaces observados, sin consultar sus fichas.',
        'Las parejas incompletas o ambiguas y sus antepasados no se muestran.',
        'Las fechas aproximadas no se muestran, pero se archivan literalmente.',
        'No se sustituyen nacimientos por bautismos ni defunciones por inscripciones.',
        'Los países que faltaban en los antepasados nuevos fueron indicados por',
        'la familia: España para las ramas gallegas e Italia para los restantes.',
        'Se agregan sus banderas sin inventar localidades.',
        'Se conservan los nombres familiares y se normalizan mayúsculas y tildes.',
        'Esta revisión compara fichas del árbol compartido; no verifica de forma',
        'independiente los documentos históricos citados por otros colaboradores.',
        '',
        'DECISIONES Y DISCREPANCIAS',
    ]
    lines.extend('- ' + note for note in edits['notes'])
    for supplement in edits.get('researchSupplements', []):
        # Markdown hard-break spaces have no meaning in this plain-text appendix.
        # The separate original supplement files remain byte-for-byte intact.
        source_text = '\n'.join(line.rstrip() for line in (DOCS / supplement).read_text().splitlines())
        lines += ['', 'INVESTIGACIÓN COMPLEMENTARIA — ' + supplement, source_text, '']
    lines += ['', 'ÁRBOL SELECCIONADO PARA LA PÁGINA', 'Cada sangría representa una generación.', '']

    def tree(key, depth=0, label=''):
        person = people[key]
        indent = '  ' * depth
        lines.append(indent + label + person['name'])
        for event, title in [('birth', 'Nacimiento'), ('death', 'Defunción')]:
            value = person.get(event + 'Date') or str(person.get(event + 'Year', ''))
            lines.append(f'{indent}  {title}: {display_date(value)}')
        place = ', '.join(filter(None, [person.get('birthPlace'), COUNTRY_NAMES.get(person.get('birthCountry'))]))
        lines.append(f'{indent}  Lugar de nacimiento: {place or "sin dato"}')
        if person.get('familysearchId'):
            lines.append(f'{indent}  Perfil: https://www.familysearch.org/en/tree/person/details/{person["familysearchId"]}')
        lines.append('')
        for relation, title in [('father', 'Padre: '), ('mother', 'Madre: ')]:
            if relation in person:
                tree(person[relation], depth + 1, title)

    for key in original['roots']:
        tree(key)
    lines += [
        personal_notes({key: person for key, person in people.items() if key in maternal}),
        'DATOS FAMILIARES ANTERIORES A ESTA REVISIÓN',
        'Copia íntegra: conserva también los valores que difieren de FamilySearch.',
        json.dumps(original, ensure_ascii=False, indent=2),
        '',
        raw_archive(profiles, {key: people[key] for key in maternal}),
    ]
    return '\n'.join(lines)


def main():
    rows = [json.loads(line) for line in SOURCE.read_text().splitlines() if line.strip()]
    profiles = {p['id']: p for p in rows}
    assert len(profiles) == len(rows) == 70
    original, edits = json.loads(ORIGINAL.read_text()), json.loads(EDITS.read_text())
    family_path = ROOT / 'data/family.json'
    family = json.loads(family_path.read_text())
    people = prepare(family, profiles, original, edits)
    text = research_text(profiles, original, people, edits)
    if '--check' in sys.argv:
        assert family['people'] == people, 'Maternal website data is out of sync'
        assert TEXT.read_text() == text, 'Maternal research text is out of sync'
        print('Maternal research: original data, full archive, and curated website are synchronized.')
        return
    TEXT.write_text(text)
    family['people'] = people
    people_json = ',\n'.join('    ' + json.dumps(key) + ': ' + json.dumps(person, ensure_ascii=False) for key, person in people.items())
    family_path.write_text('{\n  "root": ' + json.dumps(family['root']) + ',\n  "people": {\n' + people_json + '\n  }\n}\n')
    print(f'Saved {TEXT.name}; {len(people)} people in the full website tree.')


if __name__ == '__main__':
    main()
