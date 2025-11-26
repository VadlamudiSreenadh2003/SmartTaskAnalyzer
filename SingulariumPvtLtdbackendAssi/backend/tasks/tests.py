from django.test import TestCase
from .scoring import score_tasks
from datetime import date

class ScoringTests(TestCase):

    def test_high_impact(self):
        tasks = [{
            "title": "A",
            "due_date": date.today().isoformat(),
            "estimated_hours": 5,
            "importance": 10,
            "dependencies": []
        }]
        result = score_tasks(tasks, "high_impact")
        self.assertGreater(result[0]["score"], 1)

    def test_fastest_wins(self):
        tasks = [
            {"title": "A", "due_date": date.today().isoformat(), "estimated_hours": 5, "importance": 5, "dependencies": []},
            {"title": "B", "due_date": date.today().isoformat(), "estimated_hours": 1, "importance": 5, "dependencies": []},
        ]
        result = score_tasks(tasks, "fastest_wins")
        self.assertEqual(result[0]["title"], "B")

    def test_overdue_task(self):
        tasks = [{
            "title": "Late",
            "due_date": "2020-01-01",
            "estimated_hours": 3,
            "importance": 7,
            "dependencies": []
        }]
        result = score_tasks(tasks)
        self.assertTrue(result[0]["score"] > 1)
