import asyncio
import unittest

from koans import async_typing_exercises


class TestAsyncioBasics(unittest.IsolatedAsyncioTestCase):
    async def test_gather_two(self):
        async def a():
            await asyncio.sleep(0)
            return 1

        async def b():
            await asyncio.sleep(0)
            return 2

        self.assertEqual([1, 2], await async_typing_exercises.gather_two(a, b))

    async def test_timeout(self):
        async def slow():
            await asyncio.sleep(0.05)
            return 123

        value = await async_typing_exercises.with_timeout(slow, timeout_s=0.001, default=-1)
        self.assertEqual(-1, value)


class TestTypingPatterns(unittest.TestCase):
    def test_parse_ints(self):
        self.assertEqual([1, 2, 3], async_typing_exercises.parse_ints(["1", "2", "3"]))

    def test_group_by_key(self):
        items = [{"k": "a", "v": 1}, {"k": "a", "v": 2}, {"k": "b", "v": 3}]
        grouped = async_typing_exercises.group_by(items, key=lambda d: d["k"])
        self.assertEqual({"a": [{"k": "a", "v": 1}, {"k": "a", "v": 2}], "b": [{"k": "b", "v": 3}]}, grouped)


if __name__ == "__main__":
    unittest.main(verbosity=2)

