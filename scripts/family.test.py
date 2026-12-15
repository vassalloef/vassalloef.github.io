#!/usr/bin/env python3
"""Regression checks for dates transcribed in several languages and deep trees."""
import unittest
import json
from check_family import validate_family, validate_regions, validate_places
from import_familysearch import EDITS, exact_date, curate_people
import import_maternal_familysearch as maternal
from family_research import raw_archive


class FamilyDates(unittest.TestCase):
    def test_exact_dates_preserve_original_day_and_precision(self):
        cases = {
            '20/11/1938': '1938-11-20',
            '24 de septiembre de 1864': '1864-09-24',
            '05 Jan 1882': '1882-01-05',
            '8 giugno 1852': '1852-06-08',
            '1 maggio 1676': '1676-05-01',
            '19 Jun 1632': '1632-06-19',
            '1792': '1792',
            'agosto de 1688': '1688-08',
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(exact_date(raw), expected)

    def test_estimates_never_become_exact_years(self):
        for raw in ['', 'aproximadamente 1821', 'Aproximadamente 1785', 'about 1742', 'circa 1772', 'before 1800', 'entre 1800 y 1810']:
            with self.subTest(raw=raw):
                self.assertIsNone(exact_date(raw))

    def test_invalid_or_unrecognized_dates_require_review(self):
        for raw in ['31/02/1800', '12 smarch 1700', '1800?']:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                exact_date(raw)

    def test_deep_ancestor_graph_is_not_truncated(self):
        people = {str(i): {'name': f'Ancestor {i}', 'father': str(i + 1)} for i in range(13)}
        people['13'] = {'name': 'Oldest ancestor', 'deathDate': '1674-11-02'}
        self.assertEqual(len(validate_family({'root': '0', 'people': people})), 14)
        people['13']['father'] = '0'
        with self.assertRaisesRegex(AssertionError, 'cycle'):
            validate_family({'root': '0', 'people': people})

    def test_impossible_lifespan_is_rejected(self):
        family = {'root': 'a', 'people': {'a': {'name': 'A', 'birthDate': '1864-09-24', 'deathDate': '1864-09-23'}}}
        with self.assertRaisesRegex(AssertionError, 'death precedes birth'):
            validate_family(family)

    def test_incomplete_pairs_and_their_ancestors_are_removed(self):
        edits = json.loads(EDITS.read_text())
        people = {
            'child': {'name': 'Child Name', 'mother': 'mother', 'father': 'father'},
            'mother': {'name': 'Maria', 'father': 'grandfather'},
            'father': {'name': 'Angelo RODINO'},
            'grandfather': {'name': 'Grandfather Name'},
        }
        self.assertEqual(curate_people(people, 'child', edits), {'child': {'name': 'Child Name'}})
        del people['mother']
        del people['child']['mother']
        self.assertEqual(curate_people(people, 'child', edits), {'child': {'name': 'Child Name'}})

    def test_rodino_line_stops_at_bernardino(self):
        edits = json.loads(EDITS.read_text())
        people = {
            'bernardino': {'name': 'Bernardino Rodino', 'familysearchId': 'GXX8-98H', 'father': 'francesco', 'mother': 'margherita'},
            'francesco': {'name': 'Francesco RODINO', 'familysearchId': 'G9RK-2GZ', 'father': 'earlier'},
            'margherita': {'name': 'Margherita'},
            'earlier': {'name': 'Earlier Name'},
        }
        result = curate_people(people, 'bernardino', edits)
        self.assertEqual(set(result), {'bernardino'})
        self.assertNotIn('father', result['bernardino'])
        self.assertNotIn('mother', result['bernardino'])


class MaternalResearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profiles = {p['id']: p for p in map(json.loads, maternal.SOURCE.read_text().splitlines())}
        cls.original = json.loads(maternal.ORIGINAL.read_text())
        cls.edits = json.loads(maternal.EDITS.read_text())
        cls.family = json.loads((maternal.ROOT / 'data/family.json').read_text())
        cls.people = maternal.prepare(cls.family, cls.profiles, cls.original, cls.edits)

    def test_conflicting_family_dates_and_missing_source_data_survive(self):
        self.assertEqual(self.people['omar-1922']['birthYear'], 1922)
        self.assertEqual(self.people['omar-1922']['deathYear'], 1976)
        self.assertNotIn('birthDate', self.people['omar-1922'])
        self.assertEqual(self.people['ana-maria']['birthYear'], 1919)
        self.assertEqual(self.people['ana-maria']['deathYear'], 1971)
        self.assertEqual(self.people['ana-maria']['birthPlace'], 'Salto')
        self.assertEqual(self.people['gregoria-alegre']['birthCountry'], 'UY')
        self.assertEqual(self.people['cecilia-josefina']['father'], 'jose-bravo')
        self.assertEqual(self.people['cecilia-josefina']['mother'], 'julia-codutti')
        self.assertEqual(self.people['francisco-teodoro']['birthDate'], '1932-04-15')
        self.assertTrue(set(self.original['people']) <= set(self.people))

    def test_dubious_parents_duplicates_and_incomplete_couples_are_not_displayed(self):
        for key in ['luigi-codutti', 'luigia-corina-metica', 'fs-g7y6-585', 'fs-g7yp-d33', 'giussepe-peregrini']:
            self.assertNotIn('father', self.people[key])
            self.assertNotIn('mother', self.people[key])
        ids = {p.get('familysearchId') for p in self.people.values()}
        self.assertFalse(ids & {'GQGL-XZB', 'GQGG-SC3', 'G48F-3FD', 'GNZX-B5B', 'GNZF-S3V', 'G7YT-1QS'})
        self.assertEqual(self.people['jose-athos']['father'], 'mateo-sassari')
        self.assertEqual(self.people['carmen']['mother'], 'fs-g7y6-585')
        self.assertEqual(self.people['delfina']['father'], 'fs-pm1g-bcg')
        for key, person in self.people.items():
            child_year = person.get('birthDate', str(person.get('birthYear', '')))
            for relation in ('father', 'mother'):
                parent = self.people.get(person.get(relation), {})
                parent_year = parent.get('birthDate', str(parent.get('birthYear', '')))
                if child_year and parent_year:
                    self.assertLess(int(parent_year[:4]), int(child_year[:4]), key)

    def test_estimates_and_family_country_decisions_keep_the_raw_source(self):
        self.assertNotIn('birthDate', self.people['fs-g2b5-ky9'])
        self.assertNotIn('birthDate', self.people['fs-gf29-1df'])
        self.assertEqual(self.people['fs-g7yp-d33']['birthCountry'], 'IT')
        self.assertEqual(self.people['fs-pm1g-bcg']['birthCountry'], 'BE')
        for key in ['fs-gh43-vrz', 'fs-g8s5-wxk', 'fs-g8s5-717']:
            self.assertEqual(self.people[key]['birthCountry'], 'ES')
        self.assertNotIn('birthPlace', self.people['fs-g7yp-d33'])
        self.assertEqual(self.people['fs-pm1g-bcg']['birthPlace'], 'Hansbeke, Flandes Oriental')
        self.assertEqual(self.profiles['PM1G-BCG']['birth']['place'], '')
        self.assertEqual(self.profiles['G7YP-D33']['birth']['place'], '')
        archive = raw_archive(self.profiles, self.people)
        for profile in self.profiles.values():
            self.assertIn(json.dumps(profile, ensure_ascii=False, indent=2), archive)
        self.assertIn('aproximadamente 1780', archive)
        self.assertIn('la Cruz Verón', archive)
        self.assertIn('GQGG-7MQ', archive)

    def test_documentary_supplement_overrides_snapshot_without_inventing_dates_or_parents(self):
        delfina = self.people['delfina']
        self.assertEqual(delfina['birthDate'], '1890-07-20')
        self.assertEqual(delfina['deathDate'], '1981-06-20')
        self.assertEqual(delfina['birthPlace'], 'Empedrado, Corrientes')
        for key, name in [('fs-pm1g-bcg', 'Pedro Van de Voorde'), ('fs-pm1p-n7k', 'María Mathilda D’haenens')]:
            person = self.people[key]
            self.assertEqual(person['name'], name)
            self.assertEqual(person['birthCountry'], 'BE')
        self.assertEqual(self.profiles['LCZC-NHK']['death']['date'], '1950')
        self.assertEqual(maternal.prepare({'root': self.family['root'], 'people': self.people}, self.profiles, self.original, self.edits), self.people)

    def test_supplement_notes_preserve_identity_context_and_previous_personal_notes(self):
        supplement = json.loads((maternal.DOCS / 'silvia-zampa-research-2026-12-15.json').read_text())
        notes = json.loads((maternal.ROOT / 'data/family_notes.json').read_text())
        labels = {'es': {'biography': '', 'context': 'Contexto: ', 'inference': 'Inferencia: '}, 'en': {'biography': '', 'context': 'Context: ', 'inference': 'Inference: '}}
        for record in supplement['people']:
            if record['action'] == 'add':
                continue
            key = self.edits['supplementLocalIds'][record['key']]
            if record['child_key']:
                child = self.people[self.edits['supplementLocalIds'][record['child_key']]]
                self.assertIn(key, [child.get('father'), child.get('mother')])
            for fact in record['facts']:
                if record['facts'].index(fact) in self.edits['supersededSupplementFacts']['silvia-zampa-research-2026-12-15.json'].get(record['key'], []):
                    for lang in ('es', 'en'):
                        self.assertNotIn(labels[lang][fact['kind']] + fact[lang], notes[key][lang])
                    continue
                for lang in ('es', 'en'):
                    text = labels[lang][fact['kind']] + fact[lang]
                    self.assertEqual(notes[key][lang].count(text), 1)
        for key in ('luis-bravo', 'santiago-zampa'):
            self.assertIn('a unos 3 km entre sí', notes[key]['es'])
        self.assertIn('desertó en 1814', notes['fs-g451-7d6']['es'])

    def test_country_regions_only_include_relatives_whose_town_is_unknown(self):
        _, mapped = validate_regions(self.family)
        unknown = {'bruno-dhaenens', 'coleta-bultinck', 'benedictus-dominicus-van-de-voorde', 'theresia-teirlinck', 'joannes-de-weert', 'joanna-catharina-plets'}
        self.assertEqual(mapped, dict.fromkeys(unknown, 'country-be'))
        # A future known town must leave the country-only group automatically.
        family = json.loads(json.dumps(self.family))
        family['people']['bruno-dhaenens']['birthPlace'] = 'Documented town'
        _, mapped = validate_regions(family)
        self.assertEqual(mapped, dict.fromkeys(unknown - {'bruno-dhaenens'}, 'country-be'))

    def test_belgian_records_extend_complete_couples_and_preserve_date_precision(self):
        ids = self.edits['belgianSupplementLocalIds']
        p = self.people
        self.assertEqual(p[ids['pedro']]['birthDate'], '1855-03-05')
        self.assertEqual(p[ids['matilde']]['birthDate'], '1857-01-30')
        self.assertEqual(p[ids['matilde']]['birthPlace'], 'Nevele, Flandes Oriental')
        _, towns = validate_places(self.family)
        self.assertEqual(towns[ids['matilde']], towns[ids['francies']])
        self.assertEqual(towns[ids['matilde']], 'be-2790235')
        self.assertEqual(p[ids['juan']]['birthDate'], '1823-07-20')
        self.assertEqual(p[ids['bruno']]['deathDate'], '1871-12-01')
        self.assertEqual(p[ids['henricus']]['birthDate'], '1793-11-17')
        self.assertEqual(p[ids['marieweert']]['birthDate'], '1791-08-05')
        for key in ('francies', 'gyssels'):
            self.assertNotIn('birthDate', p[ids[key]])
            self.assertNotIn('birthYear', p[ids[key]])
            self.assertNotIn('father', p[ids[key]])
            self.assertNotIn('mother', p[ids[key]])
        for key in ('bruno', 'coleta', 'benedictus', 'teirlinck', 'jweert', 'plets'):
            self.assertEqual(p[ids[key]]['birthCountry'], 'BE')
            self.assertNotIn('birthPlace', p[ids[key]])
        self.assertEqual(len(self.edits['additionalPeople']), 12)
        for child, father, mother in [('pedro', 'juan', 'virginia'), ('matilde', 'bruno', 'coleta'), ('juan', 'henricus', 'marieweert'), ('virginia', 'francies', 'gyssels'), ('henricus', 'benedictus', 'teirlinck'), ('marieweert', 'jweert', 'plets')]:
            self.assertEqual(p[ids[child]]['father'], ids[father])
            self.assertEqual(p[ids[child]]['mother'], ids[mother])
        supplement = json.loads((maternal.DOCS / 'belgian-branch-research-2026-12-15.json').read_text())
        notes = json.loads((maternal.ROOT / 'data/family_notes.json').read_text())
        for record in supplement['people']:
            if record['key'] not in ids:
                self.assertFalse(any(person['name'] == record['set']['name'] for person in p.values()))
                continue
            for fact in record['facts']:
                for lang in ('es', 'en'):
                    self.assertEqual(notes[ids[record['key']]][lang].count(fact[lang]), 1)


if __name__ == '__main__':
    unittest.main()
