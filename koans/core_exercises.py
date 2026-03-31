from __future__ import annotations

import os
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    """
    Koan: implement a small value object with a useful data model.

    TODO:
    - `__repr__` should be exactly "Point(x=2, y=3)" for Point(2, 3)
    - `__str__` should be exactly "(2, 3)" for Point(2, 3)
    - `__add__` should add coordinates and return a new Point
    """

    x: int
    y: int

    # TODO: implement __repr__, __str__, __add__


def is_iterable(obj: object) -> bool:
    """TODO: return True if `iter(obj)` works."""
    raise NotImplementedError


def is_iterator(obj: object) -> bool:
    """
    TODO: return True if `obj` is an iterator (i.e., `iter(obj) is obj`).
    """
    raise NotImplementedError


def squares_of_evens(values: Iterable[int]) -> Iterator[int]:
    """
    TODO: yield squares of even ints from `values` using a generator.
    Example: [1,2,3,4] -> yields 4, 16
    """
    raise NotImplementedError


@contextmanager
def temporary_env(key: str, value: str):
    """
    TODO: temporarily set os.environ[key] to value within the context, restoring
    the previous state afterward (unset if it didn't exist).
    """
    raise NotImplementedError


def parse_int_or_default(text: str, *, default: int) -> int:
    """
    TODO: return int(text) if possible; otherwise return `default`.
    """
    raise NotImplementedError


def compose(f: Callable[[int], int], g: Callable[[int], int]) -> Callable[[int], int]:
    """
    TODO: return a new function h such that h(x) == f(g(x)).
    """
    raise NotImplementedError

