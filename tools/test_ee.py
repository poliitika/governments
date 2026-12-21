import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = json.loads((ROOT / 'data/ee.json').read_text(encoding='utf-8'))
CABINETS = SNAPSHOT['governments']
PARTIES = ROOT.parent / 'parties/data/ee.json'


class EstonianGovernmentTest(unittest.TestCase):
    def test_handovers(self):
        rows = sorted(CABINETS.values(), key=lambda row: row['start_date'])
        for previous, current in zip(rows, rows[1:]):
            self.assertLess(previous['start_date'], previous['end_date'])
            self.assertEqual(previous['end_date'], current['start_date'])
        self.assertIsNone(rows[-1]['end_date'])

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
                            self.assertIn(partner['party_id'], parties)
