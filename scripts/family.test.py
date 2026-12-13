#!/usr/bin/env python3
"""Regression checks for dates transcribed in several languages and deep trees."""
import unittest
import json
from check_family import validate_family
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
        self.assertEqual(self.people['fs-pm1g-bcg']['birthCountry'], 'IT')
        for key in ['fs-gh43-vrz', 'fs-g8s5-wxk', 'fs-g8s5-717']:
            self.assertEqual(self.people[key]['birthCountry'], 'ES')
        self.assertNotIn('birthPlace', self.people['fs-g7yp-d33'])
        self.assertNotIn('birthPlace', self.people['fs-pm1g-bcg'])
        self.assertEqual(self.profiles['G7YP-D33']['birth']['place'], '')
        archive = raw_archive(self.profiles, self.people)
        for profile in self.profiles.values():
            self.assertIn(json.dumps(profile, ensure_ascii=False, indent=2), archive)
        self.assertIn('aproximadamente 1780', archive)
        self.assertIn('la Cruz Verón', archive)
        self.assertIn('GQGG-7MQ', archive)


if __name__ == '__main__':
    unittest.main()
