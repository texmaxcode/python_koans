import json
import re
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path

from koans import stdlib_exercises


class TestJson(unittest.TestCase):
    def test_roundtrip_json(self):
        obj = {"a": 1, "b": [2, 3], "c": {"d": "x"}}
        s = stdlib_exercises.to_pretty_json(obj)
        self.assertTrue(s.endswith("\n"))
        self.assertEqual(obj, json.loads(s))


class TestDatetime(unittest.TestCase):
    def test_parse_iso_utc(self):
        dt = stdlib_exercises.parse_iso8601_utc("2026-03-31T12:34:56Z")
        self.assertEqual(datetime(2026, 3, 31, 12, 34, 56, tzinfo=UTC), dt)

    def test_humanize_timedelta(self):
        self.assertEqual("2d 3h", stdlib_exercises.humanize(timedelta(days=2, hours=3, minutes=4)))
        self.assertEqual("0s", stdlib_exercises.humanize(timedelta(seconds=0)))


class TestRegex(unittest.TestCase):
    def test_extract_emails(self):
        text = "Contact: a@example.com, b.smith@foo.io; ignore: not-an-email@"
        emails = stdlib_exercises.extract_emails(text)
        self.assertEqual(["a@example.com", "b.smith@foo.io"], emails)
        for e in emails:
            self.assertIsNotNone(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", e))


class TestPathlib(unittest.TestCase):
    def test_safe_write_text(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "nested" / "file.txt"
            stdlib_exercises.safe_write_text(p, "hello")
            self.assertEqual("hello", p.read_text(encoding="utf-8"))


class TestContextlib(unittest.TestCase):
    def test_suppress_keyerror(self):
        d = {"a": 1}
        stdlib_exercises.delete_key_if_present(d, "missing")
        self.assertEqual({"a": 1}, d)
        stdlib_exercises.delete_key_if_present(d, "a")
        self.assertEqual({}, d)


if __name__ == "__main__":
    unittest.main(verbosity=2)

