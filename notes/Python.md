# Python Notes

## Understanding Python Environments

### Python installation compared to JavaScript

| Component | Responsibility | JavaScript equivalent |
|---|---|---|
| Python interpreter | Executes Python code | Node.js |
| Python standard library | Built-in modules such as `json`, `os`, `math` | Node.js built-in modules |
| pip | Installs third-party packages | npm |
| site-packages | Contains installed third-party packages | `node_modules` |
| Scripts directory | Contains installed executable commands | `node_modules/.bin` (rough equivalent) |
| venv | Creates isolated Python environments | No direct equivalent required in typical Node.js projects |

JavaScript generally isolates dependencies by project directory. Python generally isolates dependencies by interpreter environment. Without a virtual environment, this would normally install the package into your base Python environment, or into a user-level package directory depending on your configuration.

> A virtual environment is effectively Python's equivalent to project-level dependency isolation, with additional interpreter-related configuration.

### Create Virtual environment

| Terminal | Activation command |
|---|---|
| Git Bash — Windows | `source .venv/Scripts/activate` |
| Bash — Linux | `source .venv/bin/activate` |
| PowerShell | `.\.venv\Scripts\Activate.ps1` |
| CMD | `.venv\Scripts\activate.bat` |

#### VE in cli

```bash
# Create
py -3.15 -m venv .venv

# Activate
.venv\Scripts\activate.bat

# Check
python --version
where python
python -m pip --version
python -m pip list
```

> Deactivate the environment with `deactivate`.

| Part | Meaning |
|---|---|
| `py` | Python launcher / Install Manager command |
| `-3.15` | Select Python 3.15 explicitly |
| `-m` | Execute a Python module as a program |
| `venv` | Python's built-in virtual environment module |
| `.venv` | Directory in which to create the environment |

This creates a new folder `.venv` in the current project.

| File or directory | Purpose |
|---|---|
| `Scripts/python.exe` | Python executable for this environment |
| `Scripts/pip.exe` | Package installer for this environment |
| `Lib/site-packages` | Project-specific installed dependencies |
| `Include` | Headers used for certain Python extensions |
| `activate.bat` | Activation script for CMD |
| `Activate.ps1` | Activation script for PowerShell |
| `pyvenv.cfg` | Configuration connecting the environment to the base Python installation |

> A virtual environment is not a completely independent Python installation. It has its own executable entry point and package directory but relies on the underlying Python installation for core runtime components and the standard library.

Uninstalling a base Python installation can break virtual environments created from it.

Activation primarily modifies environment variables in your current terminal session, especially `PATH`, so that the virtual environment's executables take precedence.

> Deleting the .venv directory removes the environment.

#### Is activation mandatory?

***Approach A — Activate the environment***

```bash
.venv\Scripts\activate.bat
python -m pip install rich
```

***Approach B — Directly use its interpreter***

```bash
.venv\Scripts\python.exe -m pip install rich
```

#### Never commit .venv to Git

| Reason | Explanation |
|---|---|
| Repository size | Dependencies can become quite large |
| Platform compatibility | Windows executables will not work on Linux |
| Machine-specific paths | Environments can reference absolute installation paths |
| Reproducibility | Dependencies should be recreated from declared requirements |
| Unnecessary duplication | Packages can be downloaded again |

> Instead, we commit our dependency declarations.

```bash
# When cloned reinstall dependencies with.
py -3.15 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -e 
```

### Python Enviroment Cheat Sheet

| Command | Purpose | Frequency |
|---|---|---|
| `py list` | List installed Python versions | Occasionally |
| `python --version` | Check active Python version | Occasionally |
| `py -3.15 -m venv .venv` | Create virtual environment | Once per project |
| `.venv\Scripts\activate.bat` | Activate environment | Every new CMD session |
| `deactivate` | Deactivate environment | As needed |
| `python -m pip list` | List installed dependencies | As needed |
| `python -m pip install rich` | Install a package | As needed |
| `python -m pip show rich` | Inspect a package | As needed |
| `python -m pip uninstall rich` | Remove a package | As needed |
| `python -m pip freeze` | Display installed dependency versions | As needed |
| `where python` | Check executable resolution | Troubleshooting |
| `python -m pip install -e .` | Install our project in editable mode | Initial project setup |
| `python -m pytest` | Run automated tests | Frequently, later |

## Function

```py
def main(argv: list[str] | None = None) -> int:
```

| Syntax | Meaning |
|---|---|
| `def` | Declare a function |
| `main` | Function name |
| `argv` | Function parameter |
| `list[str]` | List containing strings |
| `\| None` | Parameter can also be `None` |
| `= None` | Default parameter value |
| `-> int` | Expected return type |

## PyTest

> Run pytest `python -m pytest -v`.

| Apex | Python pytest |
|---|---|
| `@isTest` | Functions beginning with `test_` |
| `System.assertEquals()` | `assert` |
| Test framework utilities | Fixtures |
| `Test.startTest()` | No direct equivalent required for ordinary unit tests |

### `capsys`

`capsys` is a built-in pytest fixture that captures output written to standard output and standard error.

## Data Structures

### Dict

Accessing dict values ->

`data.data[0].id` js  would be `data["data"][0]["id"]`.

The difference between direct dictionary access and `.get()`

| Expression | Behavior if key doesn't exist |
|---|---|
| `data["usage"]` | Raises `KeyError` |
| `data.get("usage")` | Returns `None` |
| `data.get("usage", {})` | Returns the supplied default value |

Example Usage - `print("Input tokens:", usage.get("prompt_tokens", "Unavailable"))`

