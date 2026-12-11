import unittest

from app import app

FIELDS = ["sleep_quality", "headache_frequency", "academic_performance",
          "study_load", "extracurricular_activity"]


class QuestionnaireTests(unittest.TestCase):
    def test_complete_form(self):
        client = app.test_client()
        self.assertEqual(client.get("/").status_code, 200)
        response = client.post("/predict", data=dict.fromkeys(FIELDS, "3"))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Classroom model estimate", response.data)

    def test_incomplete_and_out_of_range_forms(self):
        client = app.test_client()
        for form in ({}, dict.fromkeys(FIELDS, "6"), dict.fromkeys(FIELDS, "a")):
            with self.subTest(form=form):
                response = client.post("/predict", data=form)
                self.assertEqual(response.status_code, 400)
                self.assertIn(b'role="alert"', response.data)
