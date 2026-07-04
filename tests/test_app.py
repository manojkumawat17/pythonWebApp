import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_correct_answer_shows_pass_result_for_addition(self):
        response = self.client.post(
            "/",
            data={
                "name": "Alex",
                "work_type": "Full-time",
                "salary": "50000",
                "operation": "add",
                "number1": "3",
                "number2": "4",
                "user_answer": "7",
            },
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("Pass", response.get_data(as_text=True))

    def test_wrong_answer_shows_fail_result_for_division(self):
        response = self.client.post(
            "/",
            data={"operation": "divide", "number1": "8", "number2": "2", "user_answer": "5"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("Fail", response.get_data(as_text=True))

    def test_correct_answer_shows_pass_result_for_subtraction(self):
        response = self.client.post(
            "/",
            data={"operation": "subtract", "number1": "10", "number2": "3", "user_answer": "7"},
            follow_redirects=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("Pass", response.get_data(as_text=True))


if __name__ == "__main__":
    print("starting test_app.py")
    
    unittest.main()
