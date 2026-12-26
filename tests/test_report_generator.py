import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from modules.report_generator import save_report

class TestReports(unittest.TestCase):
    def test_json_report(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch("modules.report_generator.REPORT_DIR", Path(folder)):
                path = save_report({"report_type": "Test",
                                    "results": [{"ip": "192.168.1.1"}]}, "json")
                self.assertTrue(Path(path).is_file())
    def test_bad_format(self):
        with self.assertRaises(ValueError):
            save_report({"results": []}, "xml")

if __name__ == "__main__":
    unittest.main()
