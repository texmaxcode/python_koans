## Python 3.12 overview + koans

This repo is a **practice-oriented overview of Python 3.12**:

- **Docs**: short examples of the major Python 3.12 changes.
- **Koans**: `unittest` exercises that start failing until you implement small bits of code.

### Requirements

- **Python 3.12**

### Run the koans

```bash
python3.12 -m unittest -v
```

### Contents

- `docs/python312_features.md`: “what’s new” tour with runnable snippets
- `docs/python_ecosystem.md`: popular libraries, when to use, docs links
- `koans/`: koan-style unit tests + TODO stubs you implement

### Suggested learning path

- Start with `koans/test_core_python_koans.py`
- Then `koans/test_stdlib_koans.py`
- Then `koans/test_async_typing_koans.py`
- Finish with `koans/test_python312_koans.py`

