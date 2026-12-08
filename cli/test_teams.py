import csv
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from rich.console import Console
from main import Recorder, State, parse_line, render


class TeamTests(unittest.TestCase):
    def test_examples(self):
        examples = Path(__file__).resolve().parents[1] / 'examples'
        for team in 'ABC':
            rows = [parse_line(line, team) for line in
                    (examples / f'team-{team.lower()}.txt').read_bytes().splitlines()]
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]['F'], 35 if team == 'C' else 25)
            if team == 'B':
                self.assertEqual((rows[0]['yaw_deg'], rows[0]['left_ticks'], rows[0]['right_ticks']),
                                 (-3.2, 120, 118))

    def test_partial_b_record(self):
        raw = b'R:400 F:25 L:18 Yaw:-2.1 Ticks:120,x'
        with TemporaryDirectory() as directory:
            recorder = Recorder(Path(directory), 'serial')
            state = State('serial', team='B', recorder=recorder)
            state.accept(raw)
            recorder.close()
            with recorder.path.open(encoding='utf-8') as stream:
                row, = csv.DictReader(stream)
            self.assertEqual((row['left_ticks'], row['right_ticks']), ('', ''))
            self.assertEqual((row['F'], row['yaw_deg'], row['team']), ('25.0', '-2.1', 'B'))
            self.assertEqual(row['raw_data'], raw.decode())
            self.assertIn('Ticks', row['warning'])
            screen = StringIO()
            Console(file=screen, width=110).print(render(state, 2))
            self.assertIn('400.0 cm', screen.getvalue())

    def test_missing_distance_rejected(self):
        for team in 'AB':
            with self.subTest(team=team), self.assertRaises(ValueError):
                parse_line(b'L:3 R:4', team)
