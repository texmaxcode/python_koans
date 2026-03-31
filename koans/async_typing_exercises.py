from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Iterable
from typing import TypeVar

T = TypeVar("T")
K = TypeVar("K")


async def gather_two(a: Callable[[], Awaitable[T]], b: Callable[[], Awaitable[T]]) -> list[T]:
    """
    TODO: Create/await two awaitables concurrently and return results in order [a, b].
    Implement using `asyncio.gather`.

    Note: We accept callables to avoid creating coroutines in the test if this TODO
    is still unimplemented (which would trigger "never awaited" warnings).
    """
    raise NotImplementedError


async def with_timeout(make_awaitable: Callable[[], Awaitable[T]], *, timeout_s: float, default: T) -> T:
    """
    TODO: Await the produced awaitable but return `default` if it times out.
    Implement using `asyncio.wait_for` and catching `asyncio.TimeoutError`.
    """
    raise NotImplementedError


def parse_ints(values: Iterable[str]) -> list[int]:
    """
    TODO: Convert strings to ints, raising ValueError if any element is not an int.
    """
    raise NotImplementedError


def group_by(items: Iterable[T], *, key: Callable[[T], K]) -> dict[K, list[T]]:
    """
    TODO: Group items by key(item).
    """
    raise NotImplementedError

