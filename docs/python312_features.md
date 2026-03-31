## Python 3.12 features: guided, example-first review

This document focuses on **Python 3.12 language + stdlib** changes you can use directly.
Some runtime/implementation PEPs are included as “what it is / what you can do” notes.

Suggested reading order (matches the koans):
- **Typing syntax**: PEP 695 (type params + `type` aliases), PEP 692/698/701/702
- **Stdlib additions**: `itertools.batched`, `math.sumprod`, `pathlib.Path.walk`
- **Runtime/tooling**: `sys.monitoring`, inline script metadata

### PEP 695 — Type parameter syntax (generics without `TypeVar`)

Python 3.12 adds a new way to declare type parameters:

```python
class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value

def first[T](items: list[T]) -> T:
    return items[0]
```

Notes:
- This is **syntax**, not runtime generics.
- It mainly benefits readability and type-checking.

### PEP 695 — `type` statement for type aliases

Python 3.12 adds a dedicated `type` statement for aliases:

```python
type UserId = int
type Pair[T] = tuple[T, T]
```

Notes:
- At runtime, these are instances of `typing.TypeAliasType` (useful for introspection/tools).

### PEP 701 — More flexible f-strings

Python 3.12 lifts several f-string parser restrictions. You can now write more complex
expressions (including strings that previously confused the parser) and multi-line
expressions more consistently.

Example (previously awkward in some cases):

```python
def demo(user: dict[str, str]) -> str:
    return f"{user['first']} {user['last']}"
```

Practical takeaway:
- You can more confidently use indexing and embedded quotes inside f-string expressions.

### PEP 698 — `typing.override`

Python 3.12 introduces `typing.override` for **type checkers** to validate that a method
is actually overriding a base-class method.

```python
from typing import override

class Base:
    def ping(self) -> str:
        return "base"

class Child(Base):
    @override
    def ping(self) -> str:
        return "child"
```

Practical takeaway:
- Helps catch “typo overrides” (you thought you overrode a method, but you didn’t).

### PEP 702 — `typing.deprecated`

Python 3.12 adds `typing.deprecated` to mark APIs as deprecated in a way tools can see.
At runtime, calling a deprecated function can emit `DeprecationWarning` (implementation-defined
details depend on how it’s used).

```python
from typing import deprecated

@deprecated("Use new_api() instead")
def old_api() -> int:
    return 1
```

### PEP 692 — `TypedDict` for `**kwargs` via `Unpack`

You can type `**kwargs` using a `TypedDict`:

```python
from typing import TypedDict, Unpack

class Options(TypedDict, total=False):
    retries: int
    timeout_s: float

def fetch(url: str, **kwargs: Unpack[Options]) -> str:
    return url
```

### `itertools.batched` (stdlib)

Batch an iterable into fixed-size chunks:

```python
from itertools import batched

list(batched(range(7), 3))  # [(0,1,2), (3,4,5), (6,)]
```

### `math.sumprod` (stdlib)

Compute \(\sum_i x_i \cdot y_i\) efficiently:

```python
import math
math.sumprod([1, 2, 3], [10, 20, 30])  # 140
```

### `pathlib.Path.walk` (stdlib)

Walk a directory tree with `Path` objects:

```python
from pathlib import Path

for root, dirs, files in Path(".").walk():
    ...
```

### PEP 669 — Low impact monitoring (`sys.monitoring`)

Python 3.12 adds a new monitoring API intended for profilers/debuggers with lower overhead.
You can feature-detect it:

```python
import sys
hasattr(sys, "monitoring")  # True on 3.12+
```

### PEP 684 — Per-interpreter GIL (runtime/embedding)

Python 3.12 adds infrastructure so **subinterpreters** can (in supported builds/uses)
have separate GILs. This is mainly relevant to embedding and advanced runtimes, not
typical application code.

### PEP 723 — Inline script metadata (tooling)

Python 3.12 standardizes a comment-based metadata block that tools can read from
single-file scripts (e.g., dependencies). Example shape (tool support varies):

```python
# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx"]
# ///
```

### Other notable changes (non-exhaustive)

- **Performance**: many internal optimizations (e.g., comprehension optimizations in CPython).
- **Deprecations/removals**: `distutils` is removed; use `setuptools` or `packaging`.

