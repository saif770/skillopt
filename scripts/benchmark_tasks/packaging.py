import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from generate_benchmark import _task


def get_tasks():
    tasks = []

    # ============================================================
    # EASY (8): pkg_001 to pkg_008
    # ============================================================

    tasks.append(_task(
        "pkg_001", "packaging", "easy",
        description="""# Create a Basic pyproject.toml

Create a `pyproject.toml` file from scratch for a package called `myutils` version `1.0.0`.

The file must:
- Set the build system to setuptools with a minimum version of 69.0
- Define a `[project]` table with `name = "myutils"` and `version = "1.0.0"`
- Include a `description = "A collection of utility functions"`
- Include `requires-python = ">=3.8"`""",
        starter_code="""def create_config():
    # Return the contents of pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert "build-system" in data, "Missing build-system"
    assert data["build-system"]["requires"][0].startswith("setuptools"), "Build system should use setuptools"
    assert "project" in data, "Missing [project]"
    assert data["project"]["name"] == "myutils"
    assert data["project"]["version"] == "1.0.0"
    assert data["project"]["description"] == "A collection of utility functions"
    assert data["project"]["requires-python"] == ">=3.8"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myutils"
version = "1.0.0"
description = "A collection of utility functions"
requires-python = ">=3.8"
\"\"\"""",
        hints=["Use TOML format with [build-system] and [project] tables."]
    ))

    tasks.append(_task(
        "pkg_002", "packaging", "easy",
        description="""# Add Package Metadata

A `pyproject.toml` has the name and version but is missing required metadata. Add the missing fields.

```toml
[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "cloudsync"
version = "2.1.0"
```

Add `description`, `authors` (one author: name "Alice Smith", email "alice@example.com"), `license` (MIT), and `requires-python = ">=3.9"`.""",
        starter_code="""def create_config():
    # Return the full corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    p = data["project"]
    assert p["description"], "Missing description"
    assert "authors" in p, "Missing authors"
    assert p["authors"][0]["name"] == "Alice Smith"
    assert p["authors"][0]["email"] == "alice@example.com"
    assert p["license"] == "MIT" or (isinstance(p["license"], dict) and p["license"]["text"] == "MIT"), "Missing or wrong license"
    assert p["requires-python"] == ">=3.9"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "cloudsync"
version = "2.1.0"
description = "Synchronize files across cloud storage providers"
authors = [
    {name = "Alice Smith", email = "alice@example.com"}
]
license = "MIT"
requires-python = ">=3.9"
\"\"\"""",
        hints=["Add description, authors as an array of tables, license, and requires-python to [project]."]
    ))

    tasks.append(_task(
        "pkg_003", "packaging", "easy",
        description="""# Define Dependencies with Version Constraints

A `pyproject.toml` needs dependencies added. The package requires `requests>=2.28`, `click~=8.1`, and `pydantic>=2.0,<3.0`.

```toml
[project]
name = "api-client"
version = "0.5.0"
description = "A REST API client library"
requires-python = ">=3.10"
```

Add a `dependencies` list with the three packages using proper PEP 440 version constraints.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    deps = data["project"]["dependencies"]
    assert len(deps) == 3, f"Expected 3 deps, got {len(deps)}"
    joined = " ".join(deps)
    assert "requests" in joined and ">=" in joined
    assert "click" in joined and "~=" in joined
    assert "pydantic" in joined and "<3.0" in joined
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[project]
name = "api-client"
version = "0.5.0"
description = "A REST API client library"
requires-python = ">=3.10"
dependencies = [
    "requests>=2.28",
    "click~=8.1",
    "pydantic>=2.0,<3.0",
]
\"\"\"""",
        hints=["Use a TOML inline list for dependencies with PEP 440 version specifiers."]
    ))

    tasks.append(_task(
        "pkg_004", "packaging", "easy",
        description="""# Configure Console Scripts Entry Point

A package called `mytool` needs a console script entry point that maps the command `mytool` to `mytool.cli:main`.

```toml
[project]
name = "mytool"
version = "1.0.0"
description = "A command-line tool"
```

Add the `[project.scripts]` table to define the console script.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert "project" in data and "scripts" in data["project"], "Missing [project.scripts]"
    scripts = data["project"]["scripts"]
    assert "mytool" in scripts, "Missing mytool entry"
    assert scripts["mytool"] == "mytool.cli:main"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[project]
name = "mytool"
version = "1.0.0"
description = "A command-line tool"

[project.scripts]
mytool = "mytool.cli:main"
\"\"\"""",
        hints=["Add a [project.scripts] table with a key mapping command name to module:function."]
    ))

    tasks.append(_task(
        "pkg_005", "packaging", "easy",
        description="""# Add Optional Dependencies (Extras)

A package needs optional dependency groups. It should have:
- `dev` extra: `pytest>=7.0`, `ruff>=0.1.0`
- `docs` extra: `sphinx>=5.0`, `sphinx-rtd-theme>=1.0`

```toml
[project]
name = "mylib"
version = "0.1.0"
description = "My library"
```

Add the `[project.optional-dependencies]` table.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    od = data["project"]["optional-dependencies"]
    assert "dev" in od
    assert "docs" in od
    assert "pytest>=7.0" in od["dev"]
    assert "ruff>=0.1.0" in od["dev"]
    assert "sphinx>=5.0" in od["docs"]
    assert "sphinx-rtd-theme>=1.0" in od["docs"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[project]
name = "mylib"
version = "0.1.0"
description = "My library"

[project.optional-dependencies]
dev = ["pytest>=7.0", "ruff>=0.1.0"]
docs = ["sphinx>=5.0", "sphinx-rtd-theme>=1.0"]
\"\"\"""",
        hints=["Add [project.optional-dependencies] with each extra as a key mapping to a dependency list."]
    ))

    tasks.append(_task(
        "pkg_006", "packaging", "easy",
        description="""# Specify Package Data Files

A setuptools-based package needs to include non-Python files. It should:
- Include all `.json` and `.yaml` files inside the `data/` subdirectory
- Include a `README.md` from the package root

```toml
[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "datatools"
version = "0.3.0"
description = "Data processing tools"
```

Add `[tool.setuptools.package-data]` to include the required files.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    pd = data["tool"]["setuptools"]["package-data"]
    assert "datatools" in pd
    patterns = pd["datatools"]
    assert any("*.json" in p for p in patterns), "Missing *.json pattern"
    assert any("*.yaml" in p for p in patterns), "Missing *.yaml pattern"
    assert any("README.md" in p for p in patterns), "Missing README.md"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "datatools"
version = "0.3.0"
description = "Data processing tools"

[tool.setuptools.package-data]
datatools = ["data/*.json", "data/*.yaml", "README.md"]
\"\"\"""",
        hints=["Add [tool.setuptools.package-data] with a mapping of package name to glob patterns."]
    ))

    tasks.append(_task(
        "pkg_007", "packaging", "easy",
        description="""# Use Flit as Build Backend

Switch the build backend from setuptools to flit. Flit uses `flit_core` as the build requirement and `flit_core.api` as the backend.

```toml
[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "lightweight"
version = "0.2.0"
description = "A lightweight package"
requires-python = ">=3.8"
```

Replace the build system with flit and remove the `requires-python` from `[project]` (flit reads it from the `__init__.py` `__version__` and metadata). Keep `requires-python` in `[project]` for clarity.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert any("flit_core" in r for r in data["build-system"]["requires"])
    assert data["build-system"]["build-backend"] == "flit_core.api"
    assert data["project"]["name"] == "lightweight"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["flit_core>=3.4"]
build-backend = "flit_core.api"

[project]
name = "lightweight"
version = "0.2.0"
description = "A lightweight package"
requires-python = ">=3.8"
\"\"\"""",
        hints=["Flit uses flit_core as both the build requirement and the backend module."]
    ))

    tasks.append(_task(
        "pkg_008", "packaging", "easy",
        description="""# Use Hatchling as Build Backend

Switch the build backend to hatchling. Hatchling uses `hatchling` as the build requirement.

```toml
[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "hatchdemo"
version = "1.0.0"
description = "A demo package using hatchling"
```

Replace the build system section to use hatchling as the build backend.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert "hatchling" in data["build-system"]["requires"]
    assert data["build-system"]["build-backend"] == "hatchling.build"
    assert data["project"]["name"] == "hatchdemo"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "hatchdemo"
version = "1.0.0"
description = "A demo package using hatchling"
\"\"\"""",
        hints=["Hatchling uses hatchling as the build requirement and hatchling.build as the backend."]
    ))

    # ============================================================
    # MEDIUM (20): pkg_009 to pkg_028
    # ============================================================

    tasks.append(_task(
        "pkg_009", "packaging", "medium",
        description="""# Fix Incorrect Build System

The build system table has errors. The `requires` list uses the wrong package name and the build-backend path is incorrect.

```toml
[build-system]
requires = ["pip>=23.0"]
build-backend = "setuptools.config"

[project]
name = "fixbuild"
version = "1.0.0"
description = "Fix the build system"
```

Correct the build system to use `setuptools>=69.0` and `setuptools.backends._legacy:_Backend`.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert "setuptools>=69.0" in data["build-system"]["requires"]
    assert data["build-system"]["build-backend"] == "setuptools.backends._legacy:_Backend"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "fixbuild"
version = "1.0.0"
description = "Fix the build system"
\"\"\"""",
        hints=["The build requirement should be setuptools, not pip. The backend path is setuptools.backends._legacy:_Backend."]
    ))

    tasks.append(_task(
        "pkg_010", "packaging", "medium",
        description="""# Add a MANIFEST.in for Source Distribution

The project needs a `MANIFEST.in` to include extra files in the source distribution. It must include:
- `recursive-include src/myapp/templates *.html`
- `include LICENSE`
- `include README.md`
- `recursive-include docs *.rst`
- Exclude compiled files: `global-exclude *.pyc`

Write the contents of the MANIFEST.in file as the solution string.""",
        starter_code="""def create_manifest():
    # Return the contents of MANIFEST.in as a string
    pass""",
        test_code="""def check():
    result = create_manifest()
    assert isinstance(result, str), "create_manifest must return a string"
    text = result.lower()
    assert 'recursive-include' in text and 'templates' in text and '*.html' in text
    assert 'include license' in text
    assert 'include readme.md' in text
    assert 'recursive-include' in text and 'docs' in text and '*.rst' in text
    assert 'global-exclude *.pyc' in text
    return True
check()""",
        solution="""def create_manifest():
    return \"\"\"recursive-include src/myapp/templates *.html
include LICENSE
include README.md
recursive-include docs *.rst
global-exclude *.pyc
\"\"\"""",
        hints=["Use recursive-include for directories, include for single files, and global-exclude for patterns to skip."]
    ))

    tasks.append(_task(
        "pkg_011", "packaging", "medium",
        description="""# Set Up src Layout

A project is using a flat layout but should use a `src` layout. The package source is in `src/myapp/`. Configure setuptools to use the src layout and find packages correctly.

```toml
[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myapp"
version = "1.0.0"
description = "An app with src layout"
```

Add the `[tool.setuptools.packages.find]` table with `where = ["src"]`.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    pkgfind = data["tool"]["setuptools"]["packages"]["find"]
    assert "where" in pkgfind
    assert "src" in pkgfind["where"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myapp"
version = "1.0.0"
description = "An app with src layout"

[tool.setuptools.packages.find]
where = ["src"]
\"\"\"""",
        hints=["Add [tool.setuptools.packages.find] with where = [\"src\"]."]
    ))

    tasks.append(_task(
        "pkg_012", "packaging", "medium",
        description="""# Configure Ruff Linter in pyproject.toml

Add ruff configuration to the `pyproject.toml`. Set:
- Target Python version: `py310`
- Line length: 120
- Enabled rule sets: `E`, `F`, `W`, `I`, `UP`, `B`
- Ignore rule `E501` (line too long)
- Exclude `.venv`, `build`, `dist` directories""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    ruff = data["tool"]["ruff"]
    assert ruff["target-version"] == "py310"
    assert ruff["line-length"] == 120
    assert set(ruff["lint"]["select"]) == {"E", "F", "W", "I", "UP", "B"}
    assert "E501" in ruff["lint"]["ignore"]
    assert ".venv" in ruff["exclude"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "ruffdemo"
version = "1.0.0"
description = "A project with ruff config"

[tool.ruff]
target-version = "py310"
line-length = 120
exclude = [".venv", "build", "dist"]

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B"]
ignore = ["E501"]
\"\"\"""",
        hints=["Add a [tool.ruff] table with target-version, line-length, exclude, and [tool.ruff.lint] with select and ignore."]
    ))

    tasks.append(_task(
        "pkg_013", "packaging", "medium",
        description="""# Configure MyPy in pyproject.toml

Add mypy configuration to `pyproject.toml`:
- Python version: `3.11`
- Strict mode: enabled
- Warn return any: `true`
- No implicit optional: `true`
- Exclude `tests/` and `build/` directories""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    mypy = data["tool"]["mypy"]
    assert mypy["python_version"] == "3.11"
    assert mypy["strict"] is True
    assert mypy["warn_return_any"] is True
    assert mypy["no_implicit_optional"] is True
    assert "tests" in mypy["exclude"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "mypydemo"
version = "1.0.0"
description = "A project with mypy config"

[tool.mypy]
python_version = "3.11"
strict = true
warn_return_any = true
no_implicit_optional = true
exclude = ["tests", "build"]
\"\"\"""",
        hints=["Add [tool.mypy] with python_version, strict, warn_return_any, no_implicit_optional, and exclude."]
    ))

    tasks.append(_task(
        "pkg_014", "packaging", "medium",
        description="""# Configure pytest in pyproject.toml

Add pytest configuration to `pyproject.toml`:
- Test paths: `tests/`
- Markers: `slow` and `integration`
- Addopts: `-v --tb=short`
- Filter warnings to ignore `DeprecationWarning` from `thirdlib`""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    pytest = data["tool"]["pytest"]["ini_options"]
    assert pytest["testpaths"] == ["tests"]
    assert any("slow" in m for m in pytest["markers"])
    assert any("integration" in m for m in pytest["markers"])
    assert "-v" in pytest["addopts"]
    assert "DeprecationWarning" in pytest["filterwarnings"][0]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "pytestdemo"
version = "1.0.0"
description = "A project with pytest config"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --tb=short"
markers = [
    "slow: marks tests as slow",
    "integration: marks tests as integration tests",
]
filterwarnings = [
    "ignore::DeprecationWarning:thirdlib",
]
\"\"\"""",
        hints=["Add [tool.pytest.ini_options] with testpaths, addopts, markers, and filterwarnings."]
    ))

    tasks.append(_task(
        "pkg_015", "packaging", "medium",
        description="""# Set Up Pre-commit Hooks Configuration

Create a `.pre-commit-config.yaml` file that configures:
- `pre-commit/pre-commit-hooks` rev `v4.6.0` with hooks: `trailing-whitespace`, `end-of-file-fixer`, `check-yaml`
- `psf/black` rev `24.3.0` with language version `python3.11`
- `astral-sh/ruff-pre-commit` rev `v0.3.0` with args `["--fix"]`""",
        starter_code="""def create_config():
    # Return the contents of .pre-commit-config.yaml as a string
    pass""",
        test_code="""import yaml
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = yaml.safe_load(result)
    repos = data["repos"]
    assert len(repos) == 3
    assert repos[0]["repo"] == "https://github.com/pre-commit/pre-commit-hooks"
    hooks0 = [h["id"] for h in repos[0]["hooks"]]
    assert "trailing-whitespace" in hooks0
    assert "end-of-file-fixer" in hooks0
    assert "check-yaml" in hooks0
    assert repos[1]["repo"] == "https://github.com/psf/black"
    assert repos[2]["repo"] == "https://github.com/astral-sh/ruff-pre-commit"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
  - repo: https://github.com/psf/black
    rev: 24.3.0
    hooks:
      - id: black
        language_version: python3.11
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.3.0
    hooks:
      - id: ruff
        args: [\"--fix\"]
\"\"\"""",
        hints=["Create a YAML file with repos list, each containing repo URL, rev, and hooks list."]
    ))

    tasks.append(_task(
        "pkg_016", "packaging", "medium",
        description="""# Create GitHub Actions CI Workflow

Create a `.github/workflows/ci.yml` GitHub Actions workflow that:
- Triggers on push to `main` and pull requests
- Runs on `ubuntu-latest`
- Uses Python matrix: `[3.10, 3.11, 3.12]`
- Steps: checkout, setup Python, install dependencies (`pip install -e ".[dev]"`), run ruff, run pytest""",
        starter_code="""def create_config():
    # Return the contents of .github/workflows/ci.yml as a string
    pass""",
        test_code="""import yaml
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = yaml.safe_load(result)
    assert "on" in data
    triggers = data["on"]
    assert "push" in triggers and "main" in triggers["push"]["branches"]
    assert "pull_request" in triggers
    job = data["jobs"]["ci"]
    assert job["runs-on"] == "ubuntu-latest"
    matrix = job["strategy"]["matrix"]
    assert matrix["python-version"] == [3.10, 3.11, 3.12]
    steps = job["steps"]
    assert any("checkout" in str(s).lower() for s in steps)
    assert any("actions/setup-python" in str(s) for s in steps)
    return True
check()""",
        solution="""def create_config():
    return \"\"\"name: CI

"on":
  push:
    branches: [main]
  pull_request:

jobs:
  ci:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.10, 3.11, 3.12]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: pytest
\"\"\"""",
        hints=["Use GitHub Actions YAML format with on, jobs, strategy.matrix, and steps."]
    ))

    tasks.append(_task(
        "pkg_017", "packaging", "medium",
        description="""# Create a Makefile for the Package

Create a `Makefile` with these targets:
- `install`: `pip install -e ".[dev]"`
- `lint`: `ruff check .`
- `format`: `ruff format .`
- `test`: `pytest`
- `clean`: remove `build/`, `dist/`, `*.egg-info`, `__pycache__`
- `build`: `python -m build`
- `publish`: `twine upload dist/*`""",
        starter_code="""def create_makefile():
    # Return the contents of the Makefile as a string
    pass""",
        test_code="""def check():
    result = create_makefile()
    assert isinstance(result, str), "create_makefile must return a string"
    assert "install:" in result and "pip install" in result
    assert "lint:" in result and "ruff check" in result
    assert "format:" in result and "ruff format" in result
    assert "test:" in result and "pytest" in result
    assert "clean:" in result and "rm -rf" in result
    assert "build:" in result and "python -m build" in result
    assert "publish:" in result and "twine upload" in result
    return True
check()""",
        solution="""def create_makefile():
    return \"\"\".PHONY: install lint format test clean build publish

install:
\\tpip install -e ".[dev]"

lint:
\\truff check .

format:
\\truff format .

test:
\\tpytest

clean:
\\trm -rf build dist *.egg-info __pycache__

build:
\\tpython -m build

publish:
\\ttwine upload dist/*
\"\"\"""",
        hints=["Use Makefile syntax with target: and tab-indented commands. Use .PHONY for non-file targets."]
    ))

    tasks.append(_task(
        "pkg_018", "packaging", "medium",
        description="""# Set Up tox for Multi-Python Testing

Create a `tox.ini` that tests against Python 3.9, 3.10, 3.11, and 3.12. Each environment should:
- Install the package with `pip install -e ".[dev]"`
- Run `pytest`
- Run `ruff check .`""",
        starter_code="""def create_tox():
    # Return the contents of tox.ini as a string
    pass""",
        test_code="""def check():
    result = create_tox()
    assert isinstance(result, str), "create_tox must return a string"
    assert "[tox]" in result
    assert "envlist" in result
    for v in ["py39", "py310", "py311", "py312"]:
        assert v in result
    assert "pytest" in result
    assert "ruff check" in result
    return True
check()""",
        solution="""def create_tox():
    return \"\"\"[tox]
envlist = py39, py310, py311, py312

[testenv]
deps = -e ".[dev]"
commands =
    pytest
    ruff check .
\"\"\"""",
        hints=["Use tox.ini format with [tox] envlist and [testenv] with deps and commands."]
    ))

    tasks.append(_task(
        "pkg_019", "packaging", "medium",
        description="""# Create a Dockerfile for the Package

Create a Dockerfile that:
- Uses `python:3.12-slim` as the base image
- Sets `WORKDIR /app`
- Copies `pyproject.toml` and `src/` into the image
- Installs the package with pip
- Exposes port 8000
- Runs `python -m myapp.server` as the CMD""",
        starter_code="""def create_dockerfile():
    # Return the contents of the Dockerfile as a string
    pass""",
        test_code="""def check():
    result = create_dockerfile()
    assert isinstance(result, str), "create_dockerfile must return a string"
    assert "FROM python:3.12-slim" in result
    assert "WORKDIR" in result
    assert "COPY pyproject.toml" in result
    assert "COPY src/" in result
    assert "pip install" in result.lower()
    assert "EXPOSE" in result
    assert "CMD" in result
    return True
check()""",
        solution="""def create_dockerfile():
    return \"\"\"FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
COPY src/ src/

RUN pip install -e .

EXPOSE 8000

CMD [\"python\", \"-m\", \"myapp.server\"]
\"\"\"""",
        hints=["Use standard Dockerfile instructions: FROM, WORKDIR, COPY, RUN, EXPOSE, CMD."]
    ))

    tasks.append(_task(
        "pkg_020", "packaging", "medium",
        description="""# Version Management with Single Source of Truth

Configure the package to use a single source of truth for versioning. The version should be defined in `pyproject.toml` and read at runtime using `importlib.metadata`. The `__init__.py` should read the version.

Write two files as the solution, separated by `\\n---FILE2---\\n`:
1. `pyproject.toml` with version = "3.2.1" in `[project]`
2. `src/myapp/__init__.py` that reads the version using `importlib.metadata`""",
        starter_code="""def create_files():
    # Return pyproject.toml + src/myapp/__init__.py separated by \\n---FILE2---\\n
    pass""",
        test_code="""import tomllib
def check():
    result = create_files()
    assert isinstance(result, str), "create_files must return a string"
    parts = result.split('\\n---FILE2---\\n')
    assert len(parts) == 2, "Solution must contain two files separated by ---FILE2---"
    toml_str, init_str = parts
    data = tomllib.loads(toml_str)
    assert data["project"]["version"] == "3.2.1"
    assert "importlib.metadata" in init_str
    assert "__version__" in init_str
    return True
check()""",
        solution="""def create_files():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myapp"
version = "3.2.1"
description = "An app with managed versioning"
---FILE2---
from importlib.metadata import version as _get_version

__version__ = _get_version("myapp")
\"\"\"""",
        hints=["Use importlib.metadata.version() to read the version at runtime from the installed package metadata."]
    ))

    tasks.append(_task(
        "pkg_021", "packaging", "medium",
        description="""# Fix Wrong License Format

The license field uses incorrect format. PEP 639 defines the modern way to express a license. Fix the `pyproject.toml` to use the SPDX license expression format.

```toml
[project]
name = "licensed"
version = "1.0.0"
description = "Fix my license"

[project.license]
file = "LICENSE"
```

Replace with `license = "Apache-2.0"` as a simple SPDX expression string in the `[project]` table.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    lic = data["project"]["license"]
    assert lic == "Apache-2.0", f"Expected SPDX string 'Apache-2.0', got {lic}"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[project]
name = "licensed"
version = "1.0.0"
description = "Fix my license"
license = "Apache-2.0"
\"\"\"""",
        hints=["PEP 639 uses a simple SPDX expression string for the license field."]
    ))

    tasks.append(_task(
        "pkg_022", "packaging", "medium",
        description="""# Add Classifiers to pyproject.toml

Add trove classifiers to the project metadata. The package is:
- A Python library
- Licensed under BSD-3-Clause
- Supporting Python 3.9 through 3.12
- In beta status (Development Status :: 4 - Beta)
- Topic: Software Development :: Libraries :: Python Modules

```toml
[project]
name = "classdemo"
version = "0.9.0"
description = "A demo package with classifiers"
```

Add the `classifiers` list.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    cl = data["project"]["classifiers"]
    assert any("Development Status :: 4" in c for c in cl)
    assert any("License :: OSI Approved :: BSD" in c for c in cl)
    assert any("Programming Language :: Python :: 3.10" in c for c in cl)
    assert any("Programming Language :: Python :: 3.11" in c for c in cl)
    assert any("Software Development :: Libraries" in c for c in cl)
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[project]
name = "classdemo"
version = "0.9.0"
description = "A demo package with classifiers"
classifiers = [
    "Development Status :: 4 - Beta",
    "License :: OSI Approved :: BSD License",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Software Development :: Libraries :: Python Modules",
]
\"\"\"""",
        hints=["Use PEP 508 classifier strings from PyPI's approved list."]
    ))

    tasks.append(_task(
        "pkg_023", "packaging", "medium",
        description="""# Add Project URLs

Add the `urls` section to the project metadata with:
- Homepage: `https://github.com/example/myproject`
- Documentation: `https://myproject.readthedocs.io`
- Repository: `https://github.com/example/myproject`
- Bug Tracker: `https://github.com/example/myproject/issues`""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    urls = data["project"]["urls"]
    assert urls["Homepage"] == "https://github.com/example/myproject"
    assert urls["Documentation"] == "https://myproject.readthedocs.io"
    assert urls["Repository"] == "https://github.com/example/myproject"
    assert urls["Bug Tracker"] == "https://github.com/example/myproject/issues"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myproject"
version = "1.0.0"
description = "A project with URLs"

[project.urls]
Homepage = "https://github.com/example/myproject"
Documentation = "https://myproject.readthedocs.io"
Repository = "https://github.com/example/myproject"
"Bug Tracker" = "https://github.com/example/myproject/issues"
\"\"\"""",
        hints=["Add [project.urls] table with descriptive key-value pairs."]
    ))

    tasks.append(_task(
        "pkg_024", "packaging", "medium",
        description="""# Configure Black Formatter in pyproject.toml

Add black configuration to `pyproject.toml`:
- Line length: 88 (default)
- Target version: `py311`
- Exclude: `.venv`, `build`, `dist`, `.git`
- Include: `.pyi` stub files in the source root""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    black = data["tool"]["black"]
    assert black["line-length"] == 88
    assert "py311" in black["target-version"]
    assert ".venv" in black["exclude"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "blackdemo"
version = "1.0.0"
description = "A project with black config"

[tool.black]
line-length = 88
target-version = ["py311"]
exclude = [".venv", "build", "dist", ".git"]
\"\"\"""",
        hints=["Add [tool.black] with line-length, target-version, and exclude."]
    ))

    tasks.append(_task(
        "pkg_025", "packaging", "medium",
        description="""# Configure Package Discovery for Multiple Packages

The project has two packages: `core` and `utils` both inside a `lib/` directory. Configure setuptools to find both packages.

```toml
[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "multipkg"
version = "1.0.0"
description = "A project with multiple packages"
```

Add `[tool.setuptools.packages.find]` with `where = ["lib"]` and include only `core` and `utils`.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    pkg = data["tool"]["setuptools"]["packages"]["find"]
    assert pkg["where"] == ["lib"]
    assert set(pkg["include"]) == {"core", "utils"}
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "multipkg"
version = "1.0.0"
description = "A project with multiple packages"

[tool.setuptools.packages.find]
where = ["lib"]
include = ["core", "utils"]
\"\"\"""",
        hints=["Use packages.find with where and include to specify which packages to include."]
    ))

    tasks.append(_task(
        "pkg_026", "packaging", "medium",
        description="""# Add a Readme File Reference

Configure the project to use `README.md` as the long description. Add it to the project metadata and set the content type.

```toml
[project]
name = "readmedemo"
version = "1.0.0"
description = "A project with a readme"
```

Add `readme = "README.md"` to `[project]` and add `[tool.setuptools.dynamic]` with `readme = {file = "README.md"}` if needed. For modern pyproject.toml, `readme = "README.md"` in `[project]` is sufficient.""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert data["project"]["readme"] == "README.md"
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "readmedemo"
version = "1.0.0"
description = "A project with a readme"
readme = "README.md"
\"\"\"""",
        hints=["Add readme = \"README.md\" directly to the [project] table."]
    ))

    tasks.append(_task(
        "pkg_027", "packaging", "medium",
        description="""# Configure PyPI Publishing

Add configuration for publishing to PyPI using `twine` and trusted publishing. Create a `.github/workflows/publish.yml` that:
- Triggers on GitHub release creation
- Builds the package
- Publishes to PyPI using `pypa/gh-action-pypi-publish@release/v1`""",
        starter_code="""def create_config():
    # Return the contents of .github/workflows/publish.yml as a string
    pass""",
        test_code="""import yaml
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = yaml.safe_load(result)
    assert "release" in data["on"]
    steps = data["jobs"]["publish"]["steps"]
    assert any("build" in str(s).lower() for s in steps)
    assert any("pypi" in str(s).lower() for s in steps)
    return True
check()""",
        solution="""def create_config():
    return \"\"\"name: Publish to PyPI

"on":
  release:
    types: [created]

jobs:
  publish:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install build
      - run: python -m build
      - uses: pypa/gh-action-pypi-publish@release/v1
\"\"\"""",
        hints=["Use GitHub Actions with pypa/gh-action-pypi-publish for trusted publishing to PyPI."]
    ))

    tasks.append(_task(
        "pkg_028", "packaging", "medium",
        description="""# Add Runtime Version with importlib.metadata

The `__init__.py` should expose the package version at runtime. The version is managed in `pyproject.toml`. Create a proper `__init__.py` that:
1. Uses `importlib.metadata.version()` to get the version
2. Exposes `__version__` as a string
3. Catches `PackageNotFoundError` and falls back to `"0.0.0"` if not installed

Write the contents of `__init__.py` as the solution.""",
        starter_code="""def create_init():
    # Return the contents of __init__.py as a string
    pass""",
        test_code="""def check():
    result = create_init()
    assert isinstance(result, str), "create_init must return a string"
    assert "importlib.metadata" in result
    assert "__version__" in result
    assert "PackageNotFoundError" in result
    assert "0.0.0" in result
    return True
check()""",
        solution="""def create_init():
    return \"\"\"try:
    from importlib.metadata import version, PackageNotFoundError
    __version__ = version("mypackage")
except (PackageNotFoundError, Exception):
    __version__ = "0.0.0"
\"\"\"""",
        hints=["Use a try/except block around importlib.metadata.version() with a fallback."]
    ))

    # ============================================================
    # HARD (10): pkg_029 to pkg_038
    # ============================================================

    tasks.append(_task(
        "pkg_029", "packaging", "hard",
        description="""# Create a Full Production pyproject.toml

Create a comprehensive `pyproject.toml` for a production package called `dataflow` version `2.0.0`. Must include:
- Build system: hatchling
- Project metadata: name, version, description, license (Apache-2.0), authors (2 authors), requires-python >= 3.10, classifiers, urls
- Dependencies: `numpy>=1.24`, `pandas>=2.0`, `pyarrow>=12.0`
- Optional deps: `dev` (pytest, ruff, mypy), `viz` (matplotlib, plotly)
- Scripts entry point: `dataflow = dataflow.cli:main`
- Hatch build config: include only `src/dataflow` directory""",
        starter_code="""def create_config():
    # Return the full pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert data["build-system"]["build-backend"] == "hatchling.build"
    p = data["project"]
    assert p["name"] == "dataflow"
    assert p["version"] == "2.0.0"
    assert p["license"] == "Apache-2.0"
    assert len(p["authors"]) == 2
    assert len(p["dependencies"]) == 3
    assert "dev" in p["optional-dependencies"]
    assert "viz" in p["optional-dependencies"]
    assert p["scripts"]["dataflow"] == "dataflow.cli:main"
    hb = data["tool"]["hatch"]["build"]
    assert "src/dataflow" in str(hb)
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "dataflow"
version = "2.0.0"
description = "A data pipeline framework"
license = "Apache-2.0"
requires-python = ">=3.10"
authors = [
    {name = "Alice Smith", email = "alice@dataflow.io"},
    {name = "Bob Jones", email = "bob@dataflow.io"},
]
classifiers = [
    "Development Status :: 5 - Production/Stable",
    "License :: OSI Approved :: Apache Software License",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]
dependencies = [
    "numpy>=1.24",
    "pandas>=2.0",
    "pyarrow>=12.0",
]

[project.optional-dependencies]
dev = ["pytest>=7.0", "ruff>=0.1.0", "mypy>=1.0"]
viz = ["matplotlib>=3.7", "plotly>=5.15"]

[project.scripts]
dataflow = "dataflow.cli:main"

[project.urls]
Homepage = "https://github.com/dataflow/dataflow"
Documentation = "https://dataflow.readthedocs.io"

[tool.hatch.build.targets.wheel]
packages = ["src/dataflow"]
\"\"\"""",
        hints=["Combine all sections: build-system, project metadata, dependencies, optional-dependencies, scripts, urls, and hatch build config."]
    ))

    tasks.append(_task(
        "pkg_030", "packaging", "hard",
        description="""# Fix Multiple Packaging Errors

The following `pyproject.toml` has multiple errors. Fix them all:
1. Build backend should be setuptools not poetry
2. Missing `requires` in `[build-system]`
3. `authors` should be a list of tables, not a string
4. `license` should be SPDX string not a dict
5. `classifiers` should be a list of strings, not a dict
6. Missing `requires-python`
7. Entry point format is wrong (should be `module:function`)

```toml
[build-system]
build-backend = "poetry.core.masonry.api"

[project]
name = "broken"
version = "1.0.0"
description = "Full of errors"
authors = "John Doe <john@example.com>"
license = {text = "MIT"}
classifiers = {status = "Beta"}
scripts = {broken = "broken_main"}
```""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert "setuptools>=69.0" in data["build-system"]["requires"]
    assert data["build-system"]["build-backend"] == "setuptools.backends._legacy:_Backend"
    assert isinstance(data["project"]["authors"], list)
    assert data["project"]["license"] == "MIT"
    assert isinstance(data["project"]["classifiers"], list)
    assert data["project"]["requires-python"]
    assert ":" in data["project"]["scripts"]["broken"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "broken"
version = "1.0.0"
description = "Full of errors"
authors = [{name = "John Doe", email = "john@example.com"}]
license = "MIT"
classifiers = ["Development Status :: 4 - Beta"]
requires-python = ">=3.9"
scripts = {broken = "broken.main:main"}
\"\"\"""",
        hints=["Fix each error: build-system requires, authors as list of tables, license as SPDX string, classifiers as list of strings, requires-python, and script entry point format."]
    ))

    tasks.append(_task(
        "pkg_031", "packaging", "hard",
        description="""# Create Nox Configuration

Create a `noxfile.py` that defines sessions for:
- `lint`: Run ruff check and ruff format --check (Python 3.12 only)
- `test`: Run pytest across Python 3.9, 3.10, 3.11, 3.12 with coverage
- `typecheck`: Run mypy (Python 3.12 only)
- `docs`: Build docs with sphinx (Python 3.12 only)

Use `@nox.session` decorator and `nox.options` for default sessions.""",
        starter_code="""def create_noxfile():
    # Return the contents of noxfile.py as a string
    pass""",
        test_code="""def check():
    result = create_noxfile()
    assert isinstance(result, str), "create_noxfile must return a string"
    assert "@nox.session" in result
    assert "def lint" in result
    assert "def test" in result
    assert "def typecheck" in result
    assert "def docs" in result
    assert "ruff" in result
    assert "pytest" in result
    assert "mypy" in result
    assert "3.12" in result
    assert "3.9" in result
    return True
check()""",
        solution="""def create_noxfile():
    return \"\"\"import nox

nox.options.sessions = ["lint", "test", "typecheck"]


@nox.session(python="3.12")
def lint(session):
    session.install("ruff")
    session.run("ruff", "check", ".")
    session.run("ruff", "format", "--check", ".")


@nox.session(python=["3.9", "3.10", "3.11", "3.12"])
def test(session):
    session.install("-e", ".[dev]")
    session.install("pytest-cov")
    session.run("pytest", "--cov=myapp", "--cov-report=term-missing")


@nox.session(python="3.12")
def typecheck(session):
    session.install("-e", ".[dev]")
    session.run("mypy", "src/")


@nox.session(python="3.12")
def docs(session):
    session.install("-e", ".[docs]")
    session.run("sphinx-build", "docs", "docs/_build")
\"\"\"""",
        hints=["Use nox @nox.session decorator with python parameter, session.install for dependencies, and session.run for commands."]
    ))

    tasks.append(_task(
        "pkg_032", "packaging", "hard",
        description="""# Create a Complete Docker Setup

Create a `docker-compose.yml` for a development environment with:
- A `web` service using the project's Dockerfile, mapping port 8000, with volume mount for source code
- A `db` service using `postgres:16` with a named volume for data persistence and environment variables `POSTGRES_DB=myapp` and `POSTGRES_PASSWORD=secret`
- A `redis` service using `redis:7-alpine`
- A shared network `appnet`""",
        starter_code="""def create_compose():
    # Return the contents of docker-compose.yml as a string
    pass""",
        test_code="""import yaml
def check():
    result = create_compose()
    assert isinstance(result, str), "create_compose must return a string"
    data = yaml.safe_load(result)
    services = data["services"]
    assert "web" in services
    assert "db" in services
    assert "redis" in services
    assert services["web"]["ports"] == ["8000:8000"]
    assert services["db"]["image"] == "postgres:16"
    assert services["redis"]["image"] == "redis:7-alpine"
    assert "appnet" in data["networks"]
    return True
check()""",
        solution="""def create_compose():
    return \"\"\"services:
  web:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./src:/app/src
    networks:
      - appnet
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: myapp
      POSTGRES_PASSWORD: secret
    volumes:
      - pgdata:/var/lib/postgresql/data
    networks:
      - appnet
  redis:
    image: redis:7-alpine
    networks:
      - appnet

volumes:
  pgdata:

networks:
  appnet:
\"\"\"""",
        hints=["Define services with image or build, ports, volumes, environment, and shared networks."]
    ))

    tasks.append(_task(
        "pkg_033", "packaging", "hard",
        description="""# Configure Hatch Environments

Configure hatch environments in `pyproject.toml` for:
- Default environment: install with `pip install -e ".[dev]"`, run pytest
- Type-check environment: install mypy, run mypy
- Lint environment: install ruff, run ruff check and format check
- Docs environment: install sphinx, build docs

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "hatchenvs"
version = "1.0.0"
description = "A project with hatch environments"
```""",
        starter_code="""def create_config():
    # Return the corrected pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    envs = data["tool"]["hatch"]["envs"]
    assert "default" in envs
    assert "type-check" in envs
    assert "lint" in envs
    assert "docs" in envs
    assert "pytest" in str(envs["default"]["scripts"])
    assert "mypy" in str(envs["type-check"]["scripts"])
    assert "ruff" in str(envs["lint"]["scripts"])
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "hatchenvs"
version = "1.0.0"
description = "A project with hatch environments"

[tool.hatch.envs.default]
dependencies = ["pytest>=7.0", "pytest-cov"]
scripts = ["pytest --cov=src {args}"]

[tool.hatch.envs.type-check]
dependencies = ["mypy>=1.0"]
scripts = ["mypy src/ {args}"]

[tool.hatch.envs.lint]
dependencies = ["ruff>=0.1.0"]
scripts = ["ruff check . {args}", "ruff format --check . {args}"]

[tool.hatch.envs.docs]
dependencies = ["sphinx>=5.0"]
scripts = ["sphinx-build docs docs/_build {args}"]
\"\"\"""",
        hints=["Use [tool.hatch.envs.<name>] tables with dependencies and scripts."]
    ))

    tasks.append(_task(
        "pkg_034", "packaging", "hard",
        description="""# Create a Complex CI/CD Pipeline

Create a GitHub Actions workflow `.github/workflows/ci-cd.yml` that:
- Triggers on push to main, PR, and tag push (v*)
- Has a `lint` job: ruff check and format check (Python 3.12)
- Has a `test` job: matrix Python 3.9-3.12, install deps, run pytest with coverage, upload coverage artifact
- Has a `build` job: depends on lint and test, builds sdist and wheel, uploads artifacts
- Has a `publish` job: depends on build, only on tag push, publishes to PyPI using trusted publishing""",
        starter_code="""def create_workflow():
    # Return the contents of .github/workflows/ci-cd.yml as a string
    pass""",
        test_code="""import yaml
def check():
    result = create_workflow()
    assert isinstance(result, str), "create_workflow must return a string"
    data = yaml.safe_load(result)
    triggers = data["on"]
    assert "push" in triggers
    assert "pull_request" in triggers
    jobs = data["jobs"]
    assert "lint" in jobs
    assert "test" in jobs
    assert "build" in jobs
    assert "publish" in jobs
    assert jobs["build"]["needs"] == ["lint", "test"]
    assert jobs["publish"]["needs"] == ["build"]
    return True
check()""",
        solution="""def create_workflow():
    return \"\"\"name: CI/CD

"on":
  push:
    branches: [main]
    tags: ["v*"]
  pull_request:

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ruff
      - run: ruff check .
      - run: ruff format --check .

  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.9", "3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]" pytest-cov
      - run: pytest --cov=src --cov-report=xml
      - uses: actions/upload-artifact@v4
        with:
          name: coverage-${{ matrix.python-version }}
          path: coverage.xml

  build:
    needs: [lint, test]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install build
      - run: python -m build
      - uses: actions/upload-artifact@v4
        with:
          name: dist
          path: dist/

  publish:
    needs: [build]
    if: startsWith(github.ref, 'refs/tags/v')
    runs-on: ubuntu-latest
    permissions:
      id-token: write
    steps:
      - uses: actions/download-artifact@v4
        with:
          name: dist
          path: dist/
      - uses: pypa/gh-action-pypi-publish@release/v1
\"\"\"""",
        hints=["Structure with multiple jobs, matrix strategy, needs dependencies, and conditional publish on tags."]
    ))

    tasks.append(_task(
        "pkg_035", "packaging", "hard",
        description="""# Create a Multi-Module Package Structure

Create a `pyproject.toml` for a monorepo-style package with three sub-packages: `core`, `api`, `cli`. All live under `src/myorg/`. Configure:
- Setuptools with src layout
- Include all three packages
- Each has its own entry point: `myorg-core` -> `myorg.core.cli:main`, `myorg-api` -> `myorg.api.server:main`, `myorg-cli` -> `myorg.cli.main:main`
- Shared dependencies plus per-extra optional deps""",
        starter_code="""def create_config():
    # Return the full pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    scripts = data["project"]["scripts"]
    assert "myorg-core" in scripts
    assert "myorg-api" in scripts
    assert "myorg-cli" in scripts
    pkgs = data["tool"]["setuptools"]["packages"]["find"]
    assert pkgs["where"] == ["src"]
    assert "myorg.core" in pkgs["include"]
    assert "myorg.api" in pkgs["include"]
    assert "myorg.cli" in pkgs["include"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myorg"
version = "1.0.0"
description = "My organization's monorepo package"
requires-python = ">=3.10"
dependencies = [
    "click>=8.1",
    "pydantic>=2.0",
]

[project.optional-dependencies]
api = ["fastapi>=0.100", "uvicorn>=0.23"]
cli = ["rich>=13.0"]

[project.scripts]
myorg-core = "myorg.core.cli:main"
myorg-api = "myorg.api.server:main"
myorg-cli = "myorg.cli.main:main"

[tool.setuptools.packages.find]
where = ["src"]
include = ["myorg.core", "myorg.api", "myorg.cli"]
\"\"\"""",
        hints=["Use setuptools packages.find with where=[\"src\"] and include all sub-packages. Define multiple script entry points."]
    ))

    tasks.append(_task(
        "pkg_036", "packaging", "hard",
        description="""# Configure Build Matrix for Cross-Platform Testing

Create a GitHub Actions workflow `.github/workflows/matrix.yml` that tests on:
- OS matrix: `ubuntu-latest`, `windows-latest`, `macos-latest`
- Python matrix: `3.10`, `3.11`, `3.12`
- Runs `pytest`
- Uses `fail-fast: false` so all combinations run even if one fails
- Shows a summary of results""",
        starter_code="""def create_workflow():
    # Return the contents of .github/workflows/matrix.yml as a string
    pass""",
        test_code="""import yaml
def check():
    result = create_workflow()
    assert isinstance(result, str), "create_workflow must return a string"
    data = yaml.safe_load(result)
    strategy = data["jobs"]["test"]["strategy"]
    assert strategy["fail-fast"] is False
    matrix = strategy["matrix"]
    assert "ubuntu-latest" in matrix["os"]
    assert "windows-latest" in matrix["os"]
    assert "macos-latest" in matrix["os"]
    assert "3.10" in matrix["python-version"]
    return True
check()""",
        solution="""def create_workflow():
    return \"\"\"name: Cross-Platform Matrix

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]"
      - run: pytest -v
\"\"\"""",
        hints=["Use strategy.matrix for os and python-version with fail-fast: false."]
    ))

    tasks.append(_task(
        "pkg_037", "packaging", "hard",
        description="""# Create a Package with Build-Time Version Injection

Create two files to support build-time version injection:
1. `pyproject.toml` that reads the version dynamically from `src/myapp/__init__.py` using setuptools `attr:` directive
2. `src/myapp/__init__.py` that defines `__version__ = "4.5.6"`

Write them separated by `\\n---FILE2---\\n`.""",
        starter_code="""def create_files():
    # Return pyproject.toml + __init__.py separated by \\n---FILE2---\\n
    pass""",
        test_code="""import tomllib
def check():
    result = create_files()
    assert isinstance(result, str), "create_files must return a string"
    parts = result.split('\\n---FILE2---\\n')
    assert len(parts) == 2
    toml_str, init_str = parts
    data = tomllib.loads(toml_str)
    dynamic = data["project"]["dynamic"]
    assert "version" in dynamic
    vdata = data["tool"]["setuptools"]["dynamic"]
    assert vdata["version"]["attr"] == "myapp.__version__" or vdata["version"] == "attr: myapp.__version__"
    assert '__version__ = "4.5.6"' in init_str
    return True
check()""",
        solution="""def create_files():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "myapp"
dynamic = ["version"]
description = "A package with dynamic version"

[tool.setuptools.dynamic]
version = {attr = "myapp.__version__"}
---FILE2---
__version__ = "4.5.6"
\"\"\"""",
        hints=["Use dynamic = [\"version\"] in [project] and tool.setuptools.dynamic.version = {attr = \"myapp.__version__\"}."]
    ))

    tasks.append(_task(
        "pkg_038", "packaging", "hard",
        description="""# Create a Full Project Skeleton with All Configs

Create a `pyproject.toml` that includes ALL of the following in one file:
- Build system: setuptools
- Project metadata: name `fullstack`, version `1.0.0`, description, license MIT, authors, requires-python >= 3.10
- Dependencies: `fastapi>=0.100`, `uvicorn>=0.23`, `sqlalchemy>=2.0`
- Optional deps: `dev` (pytest, ruff, mypy, pre-commit), `test` (pytest-cov, pytest-asyncio)
- Entry point: `fullstack = "fullstack.main:app"`
- Ruff config: line-length 100, select E/F/W/I/UP/B
- Mypy config: strict mode, python 3.11
- Pytest config: testpaths tests, addopts verbose
- Hatch build: packages src/fullstack""",
        starter_code="""def create_config():
    # Return the complete pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert data["project"]["name"] == "fullstack"
    assert data["project"]["version"] == "1.0.0"
    assert len(data["project"]["dependencies"]) == 3
    assert "dev" in data["project"]["optional-dependencies"]
    assert "test" in data["project"]["optional-dependencies"]
    assert data["project"]["scripts"]["fullstack"] == "fullstack.main:app"
    assert data["tool"]["ruff"]["line-length"] == 100
    assert data["tool"]["mypy"]["strict"] is True
    assert "tests" in data["tool"]["pytest"]["ini_options"]["testpaths"]
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "fullstack"
version = "1.0.0"
description = "A full-stack Python application"
license = "MIT"
authors = [{name = "Developer", email = "dev@fullstack.io"}]
requires-python = ">=3.10"
dependencies = [
    "fastapi>=0.100",
    "uvicorn>=0.23",
    "sqlalchemy>=2.0",
]

[project.optional-dependencies]
dev = ["pytest>=7.0", "ruff>=0.1.0", "mypy>=1.0", "pre-commit>=3.0"]
test = ["pytest-cov>=4.0", "pytest-asyncio>=0.21"]

[project.scripts]
fullstack = "fullstack.main:app"

[tool.ruff]
line-length = 100
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B"]

[tool.mypy]
python_version = "3.11"
strict = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --tb=short"

[tool.setuptools.packages.find]
where = ["src"]
\"\"\"""",
        hints=["Combine all configuration sections into one comprehensive pyproject.toml file."]
    ))

    # ============================================================
    # EXPERT (2): pkg_039 to pkg_040
    # ============================================================

    tasks.append(_task(
        "pkg_039", "packaging", "expert",
        description="""# Create a Plugin-Based Package System

Create a `pyproject.toml` for a package called `pluggy-app` that supports a plugin architecture using entry points. The core package should:
- Define a `pluggy_app.plugins` entry point group
- Include 3 built-in plugins as extras: `plugin-http` (requests), `plugin-db` (sqlalchemy), `plugin-cache` (redis)
- Each plugin extra should declare its dependency AND register via `[project.entry-points."pluggy_app.plugins"]`
- Include dev/test/docs optional dependency groups
- Include all tool configs (ruff, mypy, pytest, coverage)

Write the full pyproject.toml as solution.""",
        starter_code="""def create_config():
    # Return the full pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    p = data["project"]
    assert p["name"] == "pluggy-app"
    od = p["optional-dependencies"]
    assert "plugin-http" in od
    assert "plugin-db" in od
    assert "plugin-cache" in od
    assert any("requests" in d for d in od["plugin-http"])
    assert any("sqlalchemy" in d for d in od["plugin-db"])
    assert any("redis" in d for d in od["plugin-cache"])
    eps = p["entry-points"]["pluggy_app.plugins"]
    assert "http" in eps
    assert "db" in eps
    assert "cache" in eps
    assert "ruff" in str(data["tool"])
    assert "mypy" in str(data["tool"])
    assert "pytest" in str(data["tool"])
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["setuptools>=69.0"]
build-backend = "setuptools.backends._legacy:_Backend"

[project]
name = "pluggy-app"
version = "1.0.0"
description = "A plugin-based application framework"
license = "MIT"
requires-python = ">=3.10"
dependencies = ["pluggy>=1.3"]

[project.optional-dependencies]
plugin-http = ["requests>=2.31", "pluggy-app[core]"]
plugin-db = ["sqlalchemy>=2.0", "pluggy-app[core]"]
plugin-cache = ["redis>=5.0", "pluggy-app[core]"]
dev = ["pytest>=7.0", "ruff>=0.1.0", "mypy>=1.0"]
test = ["pytest-cov>=4.0", "pytest-mock>=3.12"]
docs = ["sphinx>=5.0", "sphinx-rtd-theme>=1.0"]

[project.entry-points."pluggy_app.plugins"]
http = "pluggy_app.plugins.http:HttpPlugin"
db = "pluggy_app.plugins.db:DbPlugin"
cache = "pluggy_app.plugins.cache:CachePlugin"

[project.urls]
Homepage = "https://github.com/example/pluggy-app"

[tool.ruff]
line-length = 120
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "C4", "SIM"]

[tool.mypy]
python_version = "3.11"
strict = true
plugins = ["sqlalchemy.ext.mypy.plugin"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --tb=short --strict-markers"
markers = [
    "slow: marks tests as slow",
    "integration: marks integration tests",
]

[tool.coverage.run]
source = ["pluggy_app"]

[tool.coverage.report]
fail_under = 90
show_missing = true

[tool.setuptools.packages.find]
where = ["src"]
\"\"\"""",
        hints=["Use entry-points table with quoted group name for plugins. Define extras that correspond to each plugin."]
    ))

    tasks.append(_task(
        "pkg_040", "packaging", "expert",
        description="""# Create a Workspace/Monorepo Package Configuration

Create a `pyproject.toml` for a monorepo workspace with a root package and two sub-packages managed by hatchling. The configuration should:
- Use hatchling as the build backend
- Root package `workspace` with version 1.0.0
- Define two workspace members via hatch build targets: `workspace-core` (in `packages/core/`) and `workspace-api` (in `packages/api/`)
- Each member has its own entry point group
- Include comprehensive tool configs for ruff, mypy, pytest, and coverage
- Define nox sessions equivalent in tool config for multi-environment testing
- Include a `[tool.hatch.envs]` section defining lint, test, type-check, and docs environments
- Include CI/CD best practices in the metadata (classifiers, urls, keywords)""",
        starter_code="""def create_config():
    # Return the full pyproject.toml as a string
    pass""",
        test_code="""import tomllib
def check():
    result = create_config()
    assert isinstance(result, str), "create_config must return a string"
    data = tomllib.loads(result)
    assert data["build-system"]["build-backend"] == "hatchling.build"
    p = data["project"]
    assert p["name"] == "workspace"
    assert p["version"] == "1.0.0"
    assert "workspace-core" in p["optional-dependencies"]
    assert "workspace-api" in p["optional-dependencies"]
    envs = data["tool"]["hatch"]["envs"]
    assert "lint" in envs
    assert "test" in envs
    assert "type-check" in envs
    assert "docs" in envs
    assert "ruff" in str(data["tool"])
    assert "mypy" in str(data["tool"])
    assert "pytest" in str(data["tool"])
    return True
check()""",
        solution="""def create_config():
    return \"\"\"[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "workspace"
version = "1.0.0"
description = "A monorepo workspace with multiple sub-packages"
license = "Apache-2.0"
requires-python = ">=3.10"
authors = [
    {name = "Platform Team", email = "platform@workspace.io"},
]
classifiers = [
    "Development Status :: 4 - Beta",
    "License :: OSI Approved :: Apache Software License",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Software Development :: Libraries :: Python Modules",
]
keywords = ["monorepo", "workspace", "plugins"]
dependencies = ["pluggy>=1.3"]

[project.optional-dependencies]
workspace-core = ["sqlalchemy>=2.0"]
workspace-api = ["fastapi>=0.100", "uvicorn>=0.23"]
dev = ["pytest>=7.0", "ruff>=0.1.0", "mypy>=1.0", "pre-commit>=3.0", "nox>=4.0"]
test = ["pytest-cov>=4.0", "pytest-asyncio>=0.21"]
docs = ["sphinx>=5.0", "sphinx-rtd-theme>=1.0", "myst-parser>=2.0"]

[project.urls]
Homepage = "https://github.com/workspace/workspace"
Documentation = "https://workspace.readthedocs.io"
Repository = "https://github.com/workspace/workspace"
Changelog = "https://workspace.readthedocs.io/en/latest/changelog.html"
"Bug Tracker" = "https://github.com/workspace/workspace/issues"

[tool.hatch.build.targets.wheel]
packages = ["packages/core/src/workspace_core", "packages/api/src/workspace_api"]

[tool.hatch.envs.default]
dependencies = ["pytest>=7.0", "pytest-cov"]
scripts = ["pytest --cov=packages {args}"]

[tool.hatch.envs.lint]
dependencies = ["ruff>=0.1.0"]
detached = true
scripts = ["ruff check {args:packages}", "ruff format --check {args:packages}"]

[tool.hatch.envs.type-check]
dependencies = ["mypy>=1.0", "types-requests"]
scripts = ["mypy packages/ {args}"]

[tool.hatch.envs.test]
dependencies = ["pytest>=7.0", "pytest-cov>=4.0", "pytest-asyncio>=0.21"]
scripts = ["pytest --cov=packages {args}"]

[tool.hatch.envs.docs]
dependencies = ["sphinx>=5.0", "sphinx-rtd-theme>=1.0", "myst-parser>=2.0"]
scripts = ["sphinx-build docs docs/_build {args}"]

[tool.ruff]
line-length = 120
target-version = "py310"
src = ["packages/core/src", "packages/api/src"]

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "C4", "SIM", "TCH", "RUF"]
ignore = ["E501"]

[tool.ruff.lint.isort]
known-first-party = ["workspace_core", "workspace_api"]

[tool.mypy]
python_version = "3.11"
strict = true
warn_return_any = true
no_implicit_optional = true
plugins = ["sqlalchemy.ext.mypy.plugin"]
exclude = ["packages/*/tests"]

[tool.pytest.ini_options]
testpaths = ["packages"]
addopts = "-v --tb=short --strict-markers -x"
markers = [
    "slow: marks tests as slow",
    "integration: marks integration tests",
    "unit: marks unit tests",
]
filterwarnings = [
    "ignore::DeprecationWarning:thirdlib",
]

[tool.coverage.run]
source = ["packages"]
branch = true

[tool.coverage.report]
fail_under = 85
show_missing = true
exclude_lines = [
    "pragma: no cover",
    "if TYPE_CHECKING:",
    "if __name__ == .__main__.",
]
\"\"\"""",
        hints=["Combine hatchling build config, hatch environments, and comprehensive tool configs in a single pyproject.toml."]
    ))

    return tasks
