#!/usr/bin/env python3
"""Validate the direct-ancestor graph and its unlisted generated pages."""
import json
import re
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]


def validate_family(family):
    people = family['people']
    reached = set()

    def walk(person_id, depth, path):
        assert person_id not in path, f'Ancestor cycle at {person_id}'
        assert person_id in people, f'Missing person: {person_id}'
        person = people[person_id]
        assert person.get('name', '').strip(), f'{person_id}: name is required'
        if 'birthCountry' in person:
            assert re.fullmatch(r'[A-Z]{2}', person['birthCountry']), f'{person_id}: use a two-letter country code'
        if 'birthPlace' in person:
            assert person['birthPlace'].strip() and person.get('birthCountry'), f'{person_id}: birthplace needs a known country'
        for field in ('birthYear', 'deathYear', 'age'):
            if field in person:
                assert type(person[field]) is int and person[field] >= 0, f'{person_id}: invalid {field}'
        if 'deathYear' in person:
            assert 'birthYear' in person and person['deathYear'] >= person['birthYear'], f'{person_id}: invalid lifespan'
        for field in ('birthDate', 'deathDate'):
            if field in person:
                value = person[field]
                assert isinstance(value, str) and re.fullmatch(r'\d{4}(-\d{2}){0,2}', value), f'{person_id}: use an exact ISO date, month, or year for {field}'
                date.fromisoformat((value + '-01-01')[:10] if len(value) == 4 else value + '-01' if len(value) == 7 else value)
                year_field = field.replace('Date', 'Year')
                if year_field in person:
                    assert int(value[:4]) == person[year_field], f'{person_id}: inconsistent {field}'
        if person.get('birthDate') and person.get('deathDate'):
            assert int(person['deathDate'][:4]) >= int(person['birthDate'][:4]), f'{person_id}: invalid lifespan'
            if len(person['birthDate']) == len(person['deathDate']) == 10:
                assert person['deathDate'] >= person['birthDate'], f'{person_id}: death precedes birth'
        if 'familysearchId' in person:
            assert re.fullmatch(r'[A-Z0-9]{4}-[A-Z0-9]{3}', person['familysearchId']), f'{person_id}: invalid FamilySearch ID'
        parents = [person[relation] for relation in ('mother', 'father') if person.get(relation)]
        assert len(parents) == len(set(parents)), f'{person_id}: duplicate parents'
        reached.add(person_id)
        for parent in parents:
            walk(parent, depth + 1, path | {person_id})

    walk(family['root'], 0, set())
    assert reached == set(people), 'Only the root and direct ancestors belong in family.json'
    return reached


def validate_places(family):
    places = json.loads((ROOT / 'data/family_places.json').read_text())['places']
    ids, aliases = set(), {}
    limits = {'AR': (-56, -21, -74, -53), 'UY': (-36, -30, -59, -53), 'ES': (27, 44, -19, 5), 'IT': (35, 48, 6, 19), 'BE': (49, 52, 2, 7)}
    for place in places:
        assert place['id'] not in ids, 'Duplicate map locality'
        ids.add(place['id'])
        south, north, west, east = limits[place['country']]
        assert south < place['lat'] < north and west < place['lon'] < east, f'Coordinates outside the country: {place["name"]}'
        assert place['name'] and place['aliases'] and place['source'].startswith('https://www.geonames.org/'), 'Map locality needs a source and aliases'
        for alias in place['aliases']:
            key = (place['country'], alias)
            assert key not in aliases, f'Ambiguous map alias: {key}'
            aliases[key] = place['id']
    mapped = {}
    for key, person in family['people'].items():
        if key != family['root'] and person.get('birthPlace'):
            alias = (person['birthCountry'], person['birthPlace'])
            assert alias in aliases, f'Review coordinates for the new birthplace: {alias}'
            mapped[key] = aliases[alias]
    return places, mapped


def validate_regions(family):
    regions = json.loads((ROOT / 'data/family_places.json').read_text()).get('regions', [])
    countries, ids = set(), set()
    mapped = {}
    for region in regions:
        assert region['id'] not in ids and region['country'] not in countries, 'Duplicate map country region'
        ids.add(region['id'])
        countries.add(region['country'])
        assert set(region) == {'id', 'country'}, 'Unknown-town groups must not carry map geometry or coordinates'
        for key, person in family['people'].items():
            if key != family['root'] and person.get('birthCountry') == region['country'] and not person.get('birthPlace'):
                mapped[key] = region['id']
    return regions, mapped


class FamilyPage(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.people, self.ids, self.links, self.robots, self.lang = [], [], [], '', ''
        self.flags, self.controls, self.times = [], [], []
        self.personal_notes = []
        self.map_json, self.reading_map_json = '', False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if a.get('name') == 'robots':
            self.robots = a.get('content', '')
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'script' and a.get('id') == 'family-map-data':
            self.reading_map_json = True
        if 'data-person' in a:
            self.people.append(a['data-person'])
        if tag == 'article' and 'data-note' in a:
            assert a.get('tabindex') == '0' and a.get('aria-haspopup') == 'dialog', 'Personal notes must work with the keyboard'
            self.personal_notes.append((self.people[-1], a['data-note']))
        if tag == 'time' and self.people:
            self.times.append((self.people[-1], a.get('datetime')))
        if tag == 'button' and 'data-birthplace' in a:
            self.flags.append((a.get('data-country'), a['data-birthplace']))
            assert a.get('aria-label') and a.get('aria-controls'), 'Birthplace needs an accessible name and tooltip'
        if a.get('aria-controls'):
            self.controls.append(a['aria-controls'])
        if tag in ('a', 'link', 'script', 'img'):
            self.links.append(a.get('href') or a.get('src') or '')

    def handle_data(self, data):
        if self.reading_map_json:
            self.map_json += data

    def handle_endtag(self, tag):
        if tag == 'script':
            self.reading_map_json = False


def check_output(output, family):
    places, mapped = validate_places(family)
    regions, region_people = validate_regions(family)
    for lang, prefix in [('en', ''), ('es', 'es/')]:
        html = (output / prefix / 'family/index.html').read_text()
        page = FamilyPage(html)
        assert page.lang == lang
        assert {'noindex', 'nofollow', 'noarchive'} <= set(page.robots.replace(' ', '').split(','))
        assert set(page.people) == set(family['people']), 'Missing or unexpected relatives'
        notes = json.loads((ROOT / 'data/family_notes.json').read_text())
        assert set(notes) <= set(family['people']), 'Personal note attached to an unknown relative'
        expected_notes = [(key, note.get(lang) or note['es']) for key, note in notes.items()]
        assert sorted(page.personal_notes) == sorted(expected_notes), 'Personal notes attached to the wrong cards or missing'
        assert {'birth-map-south-america', 'birth-map-europe'} <= set(page.ids), 'Both birthplace maps are required'
        map_data = json.loads(page.map_json)
        assert {site['id'] for site in map_data['sites']} == {place['id'] for place in places}, 'Missing map locality'
        rendered = [(person['id'], site['id'], person['name']) for site in map_data['sites'] for person in site['people']]
        expected = [(key, place, family['people'][key]['name']) for key, place in mapped.items()]
        assert sorted(rendered) == sorted(expected), 'Maps omitted, duplicated, or invented relatives or birthplaces'
        assert {region['id'] for region in map_data['regions']} == {region['id'] for region in regions}, 'Missing map country region'
        rendered_regions = [(person['id'], region['id'], person['name']) for region in map_data['regions'] for person in region['people']]
        expected_regions = [(key, region, family['people'][key]['name']) for key, region in region_people.items()]
        assert sorted(rendered_regions) == sorted(expected_regions), 'Country regions omitted or misplaced relatives'
        assert not set(mapped) & set(region_people), 'A relative must not appear as both a town and an unknown town'
        for region in map_data['regions']:
            assert region['precision'] == 'country' and not {'lat', 'lon', 'geometry'} & set(region), 'Unknown town must not become a birth point or country overlay'
        expected_times = {(key, person[field]) for key, person in family['people'].items() for field in ('birthDate', 'deathDate') if field in person}
        assert set(page.times) == expected_times, 'Exact dates were truncated or omitted in the generated tree'
        assert len(page.ids) == len(set(page.ids)), 'Duplicate tree IDs'
        assert set(page.controls) <= set(page.ids), 'Missing controlled tooltip'
        countries = json.loads((ROOT / 'data/family_copy.json').read_text())[lang]['countries']
        expected_flags = sorted((person['birthCountry'], ', '.join(filter(None, [person.get('birthPlace'), countries.get(person['birthCountry'], person['birthCountry'])]))) for person in family['people'].values() if person.get('birthCountry'))
        assert sorted(set(page.flags)) == sorted(set(expected_flags)), 'Missing or invented birthplace/nationality'
        assert 'livereload' not in html and 'localhost' not in html
        for person in family['people'].values():
            assert person['name'] in html
        for link in page.links:
            parsed = urlparse(link)
            if parsed.scheme or parsed.netloc:
                continue
            if parsed.path:
                local = output / parsed.path.lstrip('/')
                if parsed.path.endswith('/'):
                    local /= 'index.html'
                assert local.exists(), f'Missing family page asset: {link}'
            elif parsed.fragment:
                assert parsed.fragment in page.ids
    # Do not reveal the route through any public page, sitemap, or robots file.
    for path in output.rglob('*'):
        if not path.is_file() or path.suffix not in ('.html', '.xml', '.txt') or 'family' in path.parts:
            continue
        text = path.read_text()
        if path.suffix == '.html':
            links = FamilyPage(text).links
            assert not any('/family/' in link for link in links), f'Unlisted route linked by {path}'
        else:
            assert '/family/' not in text, f'Unlisted route exposed by {path}'
    print('Family tree: direct ancestors, both languages, local assets, noindex, and unlisted routes verified.')


if __name__ == '__main__':
    family = json.loads((ROOT / 'data/family.json').read_text())
    validate_family(family)
    validate_places(family)
    validate_regions(family)
    if '--data-only' not in sys.argv:
        check_output(ROOT / (sys.argv[1] if len(sys.argv) > 1 else 'public'), family)
