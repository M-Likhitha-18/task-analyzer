from django.test import SimpleTestCase
from datetime import date, timedelta
from .scoring import compute_scores, ScoringError

class Tests(SimpleTestCase):
    def test_sorting(self):
        tasks = [
            {"id":"1","title":"A","due_date":(date.today()+timedelta(days=1)).isoformat(),"estimated_hours":1,"importance":8},
            {"id":"2","title":"B","due_date":(date.today()+timedelta(days=12)).isoformat(),"estimated_hours":6,"importance":5},
        ]
        s = compute_scores(tasks)
        self.assertTrue(s[0]["score"] >= s[1]["score"])

    def test_past_due(self):
        tasks = [
            {"id":"1","title":"A","due_date":(date.today()-timedelta(days=2)).isoformat()},
            {"id":"2","title":"B","due_date":(date.today()+timedelta(days=20)).isoformat()},
        ]
        s = compute_scores(tasks)
        self.assertEqual(s[0]["id"], "1")

    def test_cycle(self):
        tasks = [
            {"id":"1","dependencies":["2"]},
            {"id":"2","dependencies":["1"]},
        ]
        with self.assertRaises(ScoringError):
            compute_scores(tasks)
