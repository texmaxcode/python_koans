## Python ecosystem: popular libraries (what/why + docs)

This is a curated “what you’ll actually use” list. Prefer skimming, then coming back
when you hit a real problem.

### Installing tools & packages (modern defaults)

- **pip**: the default package installer. Docs: [`pip`](https://pip.pypa.io/)
- **venv** (stdlib): create virtual environments. Docs: [`venv`](https://docs.python.org/3/library/venv.html)
- **pipx**: install CLI tools in isolated envs. Docs: [`pipx`](https://pipx.pypa.io/)
- **uv**: very fast installer/runner. Docs: [`uv`](https://docs.astral.sh/uv/)

### Formatting, linting, typing (the “quality stack”)

- **ruff**: fast linter + formatter (great default). Docs: [`ruff`](https://docs.astral.sh/ruff/)
- **black**: formatter (common in existing repos). Docs: [`black`](https://black.readthedocs.io/)
- **mypy**: static type checker (common in typed codebases). Docs: [`mypy`](https://mypy.readthedocs.io/)
- **pyright**: fast type checker (often via VS Code / Pylance). Docs: [`pyright`](https://microsoft.github.io/pyright/)

### Testing

- **pytest**: the most common test runner. Docs: [`pytest`](https://docs.pytest.org/)
- **hypothesis**: property-based testing (great for edge cases). Docs: [`hypothesis`](https://hypothesis.readthedocs.io/)

### HTTP, APIs, and web backends

- **httpx**: modern HTTP client (sync + async). Docs: [`httpx`](https://www.python-httpx.org/)
- **requests**: classic HTTP client (sync). Docs: [`requests`](https://requests.readthedocs.io/)
- **fastapi**: modern API framework (type-driven). Docs: [`fastapi`](https://fastapi.tiangolo.com/)
- **starlette**: ASGI toolkit under FastAPI. Docs: [`starlette`](https://www.starlette.io/)
- **django**: batteries-included web framework. Docs: [`django`](https://docs.djangoproject.com/)
- **flask**: minimal web framework (still widely used). Docs: [`flask`](https://flask.palletsprojects.com/)

### Data, numerics, visualization

- **numpy**: arrays + numerical computing. Docs: [`numpy`](https://numpy.org/doc/)
- **pandas**: tabular data. Docs: [`pandas`](https://pandas.pydata.org/docs/)
- **polars**: fast dataframe engine (increasingly popular). Docs: [`polars`](https://docs.pola.rs/)
- **matplotlib**: foundational plotting. Docs: [`matplotlib`](https://matplotlib.org/stable/)
- **seaborn**: statistical plotting on top of matplotlib. Docs: [`seaborn`](https://seaborn.pydata.org/)
- **plotly**: interactive charts. Docs: [`plotly`](https://plotly.com/python/)

### CLIs & user-facing terminal output

- **typer**: CLI framework built on type hints. Docs: [`typer`](https://typer.tiangolo.com/)
- **click**: mature CLI toolkit. Docs: [`click`](https://click.palletsprojects.com/)
- **rich**: beautiful terminal formatting (tables, tracebacks). Docs: [`rich`](https://rich.readthedocs.io/)

### Serialization, validation, settings

- **pydantic**: data validation + settings. Docs: [`pydantic`](https://docs.pydantic.dev/)
- **orjson**: fast JSON (when you need speed). Docs: [`orjson`](https://github.com/ijl/orjson)
- **pyyaml**: YAML parsing. Docs: [`PyYAML`](https://pyyaml.org/wiki/PyYAMLDocumentation)

### Databases

- **SQLAlchemy**: ORM + SQL toolkit. Docs: [`SQLAlchemy`](https://docs.sqlalchemy.org/)
- **psycopg**: PostgreSQL driver. Docs: [`psycopg`](https://www.psycopg.org/psycopg3/)
- **asyncpg**: async PostgreSQL driver. Docs: [`asyncpg`](https://magicstack.github.io/asyncpg/current/)
- **alembic**: DB migrations (SQLAlchemy ecosystem). Docs: [`alembic`](https://alembic.sqlalchemy.org/)

### Observability

- **loguru**: ergonomic logging (optional preference). Docs: [`loguru`](https://loguru.readthedocs.io/)
- **opentelemetry**: tracing/metrics standard. Docs: [`OpenTelemetry Python`](https://opentelemetry.io/docs/instrumentation/python/)

### When to choose what (quick heuristics)

- **Small script**: stdlib + `rich` (optional) + `httpx` if doing HTTP.
- **CLI tool**: `typer` + `ruff` + `pytest`.
- **API service**: `fastapi` + `pydantic` + `httpx` + `pytest` (+ `sqlalchemy` if DB).
- **Data work**: `pandas` or `polars` + `numpy` + `matplotlib`/`plotly`.

