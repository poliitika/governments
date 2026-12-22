import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = json.loads((ROOT / 'data/ee.json').read_text(encoding='utf-8'))
CABINETS = SNAPSHOT['governments']
PARTIES = ROOT.parent / 'parties/data/ee.json'


class EstonianGovernmentTest(unittest.TestCase):
    def test_handovers(self):
        prewar = [number for number in range(1, 28) if number != 6]
        modern = list(range(34, 55))
        self.assertEqual(set(CABINETS), {f'ee:government:{number}' for number in range(1, 55) if number != 6})
        for series in (prewar, modern):
            rows = [CABINETS[f'ee:government:{number}'] for number in series]
            for previous, current in zip(rows, rows[1:]):
                self.assertLess(previous['start_date'], previous['end_date'])
                self.assertEqual(previous['end_date'], current['start_date'])
        self.assertEqual(CABINETS['ee:government:1']['start_date'], '1918-02-24')
        self.assertEqual(CABINETS['ee:government:27']['end_date'], '1940-06-21')
        self.assertIsNone(CABINETS['ee:government:54']['end_date'])

    def test_archive_dates(self):
        dates = [
            ('1944-09-18', '1953-01-12'),
            ('1953-01-12', '1962-01-01'),
            ('1962-01-01', '1963-03-29'),
            ('1964-03-01', '1971-05-08'),
            ('1971-05-08', '1990-06-20'),
            ('1990-06-20', '1992-10-07'),
        ]
        for number, (start, end) in enumerate(dates, 28):
            with self.subTest(cabinet=number):
                row = CABINETS[f'ee:government:{number}']
                self.assertEqual((row['start_date'], row['end_date']), (start, end))
        self.assertEqual({key: row['in_exile'] for key, row in CABINETS.items() if 'in_exile' in row},
                         {f'ee:government:{number}': True for number in range(29, 34)})

    def test_archive_gap_and_overlaps(self):
        # Preserve the first match for callers that use snapshot order.
        matches_by_date = {
            '1963-03-28': [30],
            '1963-03-29': [],
            '1963-04-02': [],
            '1964-02-29': [],
            '1964-03-01': [31],
            '1990-04-12': [32],
            '1990-04-13': [34, 32],
            '1990-06-19': [34, 32],
            '1990-06-20': [34, 33],
            '1992-01-29': [34, 33],
            '1992-01-30': [35, 33],
            '1992-10-06': [35, 33],
            '1992-10-07': [35],
        }
        for day, numbers in matches_by_date.items():
            with self.subTest(day=day):
                matches = [key for key, row in CABINETS.items()
                           if row['start_date'] <= day and (row['end_date'] is None or day < row['end_date'])]
                self.assertEqual(matches, [f'ee:government:{number}' for number in numbers])

    def test_cabinet_34_working_dates(self):
        cabinet = CABINETS['ee:government:34']
        self.assertEqual(cabinet['start_date'], '1990-04-13')
        self.assertEqual(cabinet['end_date'], '1992-01-30')
        self.assertEqual([flag['field'] for flag in cabinet['flags']], ['start_date'])

    def test_estonian_coverage(self):
        changes = {
            39: ['1996-12-01', '1996-12-09'],
            45: ['2009-05-21'],
            51: ['2022-06-03'],
            54: ['2025-03-11'],
        }
        for number in range(35, 55):
            with self.subTest(cabinet=number):
                periods = CABINETS[f'ee:government:{number}']['coalitions']
                self.assertEqual([p['start_date'] for p in periods[1:]], changes.get(number, []))
                for period in periods:
                    for partner in period['partners']:
                        self.assertEqual('party_id' in partner, number >= 41)
        self.assertEqual([p['name'] for p in CABINETS['ee:government:51']['coalitions'][1]['partners']],
                         ['Eesti Reformierakond'])
        self.assertEqual({p['party_id'] for p in CABINETS['ee:government:54']['coalitions'][1]['partners']},
                         {'ee:reg:80043147', 'ee:reg:80551335'})

    def test_coalitions(self):
        for key, row in CABINETS.items():
            if 'coalitions' not in row:
                continue
            with self.subTest(cabinet=key):
                periods = row['coalitions']
                dates = [period['start_date'] for period in periods]
                self.assertEqual(dates[0], row['start_date'])
                self.assertEqual(dates, sorted(set(dates)))
                self.assertLessEqual(dates[-1], SNAPSHOT['retrieved_on'])
                if row['end_date']:
                    self.assertLess(dates[-1], row['end_date'])
                previous = None
                for period in periods:
                    self.assertFalse(set(period['sources']) - set(SNAPSHOT['sources']))
                    partners = period['partners']
                    names = {p['name'] for p in partners}
                    identities = {p.get('party_id', p['name']) for p in partners}
                    self.assertEqual(len(names), len(partners))
                    self.assertEqual(len(identities), len(partners))
                    self.assertNotEqual(identities, previous)
                    previous = identities

    @unittest.skipUnless(PARTIES.is_file(), 'Check out parties alongside governments to check links')
    def test_party_links(self):
        parties = json.loads(PARTIES.read_text(encoding='utf-8'))['parties']
        for key, row in CABINETS.items():
            for period in row.get('coalitions', []):
                for partner in period['partners']:
                    if 'party_id' in partner:
                        with self.subTest(cabinet=key, party=partner['name']):
                            party = parties[partner['party_id']]
                            if 'registered_on' in party:
                                self.assertLessEqual(party['registered_on'], period['start_date'])
                            if 'deregistered_on' in party:
                                self.assertLess(period['start_date'], party['deregistered_on'])
