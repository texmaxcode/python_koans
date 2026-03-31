## Koans (practice unit tests)

These tests are meant to be **edited by you**. They initially fail because the `koans/*_exercises.py`
modules contain TODO stubs.

### Run

```bash
python3.12 -m unittest -v
```

### How to practice

- Start with the first failing test.
- Jump to the referenced function/class in the matching `*_exercises.py` module.
- Implement the smallest thing that makes that test pass.
- Re-run tests until green.

### Recommended order

- `koans/test_core_python_koans.py` → `koans/core_exercises.py`
- `koans/test_stdlib_koans.py` → `koans/stdlib_exercises.py`
- `koans/test_async_typing_koans.py` → `koans/async_typing_exercises.py`
- `koans/test_python312_koans.py` → `koans/exercises.py` (Python 3.12-specific features)

### What each koan set covers (high level)

- **Core Python**: data model (`__repr__`, `__str__`, `__add__`), iterables vs iterators, generators,
  context managers, exceptions, function composition.
- **Stdlib**: `json`, `datetime`, `re`, `pathlib`, `contextlib`.
- **Async/typing**: `asyncio.gather`, `asyncio.wait_for`, basic typed utilities.
- **Python 3.12**: PEP 695/692/698/701/702, plus new/spotlight stdlib like `itertools.batched`,
  `math.sumprod`, `pathlib.Path.walk`, and `sys.monitoring` feature detection.

### Tip

Keep changes small. If you’re tempted to “refactor everything”, add a new helper instead and keep the
koan focused on the one concept being practiced.

