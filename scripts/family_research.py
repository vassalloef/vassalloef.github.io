"""Readable, lossless research appendices; display pruning never edits the source."""
import json
from pathlib import Path


def personal_notes(people):
    notes = json.loads((Path(__file__).resolve().parents[1] / 'data/family_notes.json').read_text())
    selected = [(person['name'], key, notes[key]['es']) for key, person in people.items() if key in notes]
    if not selected:
        return ''
    lines = ['NOTAS PERSONALES DE FABRIZIO', 'Se conservan aparte de la transcripción de FamilySearch.', '']
    for name, key, text in selected:
        lines.extend([f'{name} [{key}]', text, ''])
    return '\n'.join(lines)


def raw_archive(profiles, people):
    shown = {p.get('familysearchId'): p for p in people.values() if p.get('familysearchId')}
    lines = [
        'FICHAS ORIGINALES COMPLETAS',
        'Se conservan literalmente los valores recopilados, incluso las fechas',
        'aproximadas, los nombres incompletos y los vínculos excluidos de la página.',
        'Los campos vacíos significan que ese dato no estaba disponible en la ficha.',
        'Los datos normalizados por FamilySearch se distinguen de los escritos.',
        '',
    ]
    for source_id, profile in profiles.items():
        person = shown.get(source_id)
        lines += [
            f'{profile["name"]} [{source_id}]',
            f'https://www.familysearch.org/en/tree/person/details/{source_id}',
            'Estado en la página: ' + (f'incluido como {person["name"]}.' if person else 'excluido; se conserva para investigación.'),
            json.dumps(profile, ensure_ascii=False, indent=2),
            '',
        ]
    return '\n'.join(lines)
