import sys
import tempfile
import unittest
from pathlib import Path

from koans import exercises


class TestPEP695TypeParams(unittest.TestCase):
    def test_box_and_first_are_defined(self):
        self.assertTrue(
            hasattr(exercises, "Box"),
            "TODO: define `class Box[T]` in `koans/exercises.py` (PEP 695)",
        )
        self.assertTrue(
            hasattr(exercises, "first"),
            "TODO: define `def first[T](items: list[T]) -> T` in `koans/exercises.py` (PEP 695)",
        )

    def test_box_roundtrip(self):
        if not hasattr(exercises, "Box"):
            self.fail("Define `Box[T]` first.")
        Box = exercises.Box
        b = Box(123)
        self.assertEqual(123, b.value)

    def test_first_returns_first_item(self):
        if not hasattr(exercises, "first"):
            self.fail("Define `first[T]` first.")
        first = exercises.first
        self.assertEqual("a", first(["a", "b", "c"]))


class TestPEP695TypeAliases(unittest.TestCase):
    def test_type_alias_statement_creates_alias_objects(self):
        self.assertTrue(
            hasattr(exercises, "UserId"),
            "TODO: define `type UserId = int` in `koans/exercises.py` (PEP 695 `type` statement)",
        )
        self.assertTrue(
            hasattr(exercises, "Pair"),
            "TODO: define `type Pair[T] = tuple[T, T]` in `koans/exercises.py` (PEP 695 `type` statement)",
        )

        # These are runtime objects in 3.12+ (instances of typing.TypeAliasType).
        self.assertEqual("UserId", exercises.UserId.__name__)
        self.assertEqual("Pair", exercises.Pair.__name__)


class TestPEP692TypedDictKwargs(unittest.TestCase):
    def test_format_fetch_options_defaults(self):
        self.assertEqual(
            "retries=0,timeout_s=0.0",
            exercises.format_fetch_options(),
        )

    def test_format_fetch_options_overrides(self):
        self.assertEqual(
            "retries=2,timeout_s=1.5",
            exercises.format_fetch_options(retries=2, timeout_s=1.5),
        )


class TestStdlibBatched(unittest.TestCase):
    def test_chunked_sum(self):
        self.assertEqual([3, 7, 5], exercises.chunked_sum([1, 2, 3, 4, 5], 2))
        self.assertEqual([6], exercises.chunked_sum([1, 2, 3], 10))


class TestMathSumprod(unittest.TestCase):
    def test_dot(self):
        self.assertEqual(140, exercises.dot([1, 2, 3], [10, 20, 30]))


class TestPathlibWalk(unittest.TestCase):
    def test_count_tree(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "a").mkdir()
            (root / "a" / "f1.txt").write_text("x", encoding="utf-8")
            (root / "b").mkdir()
            (root / "b" / "c").mkdir()
            (root / "b" / "c" / "f2.txt").write_text("y", encoding="utf-8")

            counts = exercises.count_tree(root)
            self.assertEqual(3, counts.dirs)   # a, b, b/c
            self.assertEqual(2, counts.files)  # f1, f2


class TestTypingDeprecated(unittest.TestCase):
    def test_deprecated_adder_emits_warning(self):
        add = exercises.make_deprecated_adder()
        with self.assertWarns(DeprecationWarning):
            self.assertEqual(5, add(2, 3))


class TestTypingOverride(unittest.TestCase):
    def test_greeter_override_behavior(self):
        g = exercises.Greeter()
        self.assertEqual("HELLO ADA", g.greet("Ada"))


class TestPEP701FStrings(unittest.TestCase):
    def test_full_name_uses_indexing_in_fstring(self):
        self.assertEqual(
            "Ada Lovelace",
            exercises.full_name({"first": "Ada", "last": "Lovelace"}),
        )


class TestPEP669SysMonitoring(unittest.TestCase):
    def test_has_sys_monitoring(self):
        expected = hasattr(sys, "monitoring")
        self.assertEqual(expected, exercises.has_sys_monitoring())


if __name__ == "__main__":
    unittest.main(verbosity=2)

