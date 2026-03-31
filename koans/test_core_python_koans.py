import unittest

from koans import core_exercises


class TestDataModelDunder(unittest.TestCase):
    def test_repr_and_str(self):
        p = core_exercises.Point(2, 3)
        self.assertEqual("Point(x=2, y=3)", repr(p))
        self.assertEqual("(2, 3)", str(p))

    def test_addition(self):
        self.assertEqual(core_exercises.Point(4, 6), core_exercises.Point(1, 2) + core_exercises.Point(3, 4))


class TestIteratorsGenerators(unittest.TestCase):
    def test_is_iterable_not_iterator(self):
        self.assertTrue(core_exercises.is_iterable([1, 2, 3]))
        self.assertFalse(core_exercises.is_iterator([1, 2, 3]))

    def test_generator_pipeline(self):
        self.assertEqual([4, 16], list(core_exercises.squares_of_evens([1, 2, 3, 4])))


class TestContextManagers(unittest.TestCase):
    def test_temporary_env_var(self):
        import os

        key = "PY_OVERVIEW_KOAN_TMP"
        self.assertIsNone(os.environ.get(key))
        with core_exercises.temporary_env(key, "yes"):
            self.assertEqual("yes", os.environ.get(key))
        self.assertIsNone(os.environ.get(key))


class TestExceptions(unittest.TestCase):
    def test_parse_int_or_default(self):
        self.assertEqual(7, core_exercises.parse_int_or_default("7", default=0))
        self.assertEqual(0, core_exercises.parse_int_or_default("not-an-int", default=0))


class TestFunctionalTools(unittest.TestCase):
    def test_compose(self):
        def inc(x: int) -> int:
            return x + 1

        def double(x: int) -> int:
            return x * 2

        f = core_exercises.compose(double, inc)  # f(x) = double(inc(x))
        self.assertEqual(8, f(3))


if __name__ == "__main__":
    unittest.main(verbosity=2)

