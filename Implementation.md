# Implementation and ToDos

## Frequent Commands

- Run pytest -> `python -m pytest -v`
- Activate VE -> `source .venv/Scripts/activate`
- Deactivate VE -> `deactivate`

## 0.1

### Setuptools

Setuptools is a Python packaging and build library. It helps turn our source code into an installable Python package.

```text
Source code + pyproject.toml
             │
             ▼
         setuptools
             │
             ▼
     Installable package
             │
             ▼
    Python environment
```

### `pyproject.toml`

| Section | Responsibility |
|---|---|
| `[build-system]` | Defines how Python builds and installs our package |
| `[project]` | Contains application metadata and runtime dependencies |
| `[project.optional-dependencies]` | Defines additional dependency groups |
| `[project.scripts]` | Registers executable terminal commands |
| `[tool.setuptools.packages.find]` | Tells setuptools where our Python packages are located |

### Package Creation

#### `__init__.py`

It identifies the directory as a regular Python package and can contain initialization code that executes when the package is imported.

Python will execute the package's `__init__.py` when it is first imported in a process.

A Python directory can also be a namespace package without an `__init__.py`, but we do not need that functionality for our project.

#### `__main__.py`

Python looks for this file when you execute an importable package using.

```py
python -m wrangler
```

```text
wrangler                          python -m wrangler
    │                                      │
    ▼                                      ▼
Installed CLI launcher              __main__.py
    │                                      │
    └──────────────────┬───────────────────┘
                       ▼
                  cli.main()
                       │
                       ▼
                    argparse
                       │
                       ▼
               Application output
```

### Editable Installation

```bash
python -m pip install -e ".[dev]"
```

| Part | Meaning |
|---|---|
| `python -m pip` | Run pip using the active Python interpreter |
| `install` | Install a package |
| `-e` | Editable installation |
| `.` | Current project directory |
| `[dev]` | Include our optional development dependencies |

```text
Regular installation

src/wrangler ──► Installed package copy


Editable installation

src/wrangler ◄── Python environment references source
```

A regular installation normally installs a built copy of our package into the Python environment.

An editable installation makes our working source code available to the environment.

This means ordinary changes to `cli.py` will be reflected the next time we execute wrangler, without reinstalling the package.

If we change package metadata, dependencies or registered CLI commands, we may need to run the installation command again.


