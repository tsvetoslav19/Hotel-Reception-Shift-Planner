import tempfile
import unittest
from pathlib import Path

import app as app_module


class ShiftPlannerTests(unittest.TestCase):
    def setUp(self):
        # Every test uses its own empty database in a temporary folder.
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        app_module.DB_FILE = Path(self.tmp.name) / "test.db"
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, employee="Maria Silva", work_date="2026-12-21", shift_type="Morning"):
        data = {"employee": employee, "work_date": work_date, "shift_type": shift_type}
        return self.client.post("/add", data=data, follow_redirects=True)

    def test_home_loads(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_add_and_view(self):
        self.assertIn(b"Shift added", self.add().data)
        self.assertIn(b"Maria Silva", self.client.get("/").data)

    def test_blank_name_rejected(self):
        self.assertIn(b"Enter an employee name", self.add(employee=" ").data)
        self.assertIn(b"No shifts scheduled yet", self.client.get("/").data)

    def test_invalid_date_rejected(self):
        self.assertIn(b"Choose a valid date", self.add(work_date="invalid").data)

    def test_invalid_shift_rejected(self):
        self.assertIn(b"Choose a valid shift", self.add(shift_type="Lunch").data)

    def test_duplicate_rejected(self):
        self.add()
        self.assertIn(b"already has this shift", self.add().data)

    def test_edit(self):
        self.add()
        data = {"employee": "Maria Silva", "work_date": "2026-12-22", "shift_type": "Evening"}
        response = self.client.post("/edit/1", data=data, follow_redirects=True)
        self.assertIn(b"Shift updated", response.data)
        self.assertIn(b"2026-12-22", response.data)

    def test_delete(self):
        self.add()
        response = self.client.post("/delete/1", follow_redirects=True)
        self.assertIn(b"Shift removed", response.data)
        self.assertIn(b"No shifts scheduled yet", response.data)


if __name__ == "__main__":
    unittest.main()
