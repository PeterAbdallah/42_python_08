_This project has been created as part of the 42 curriculum by pabdalla_

# The Matrix - Real World Data Engineering

## Evaluator Instructions

### Running the scripts
```bash
python3 ex0/construct.py    # Exercise 0
python3 ex1/loading.py      # Exercise 1
python3 ex2/oracle.py       # Exercise 2
```

### Checking code standards
```bash
flake8      # style linter
mypy ./     # type checker
```

---

## Overview

This project introduces Python's real-world data engineering foundations through a Matrix-themed narrative. Starting from virtual environment management, progressing through package dependency systems, and culminating in secure configuration via environment variables, each exercise builds a more complete and production-ready toolset — ending in a fully functional environment-aware data pipeline.

---

## Concepts Covered

- Detecting and managing **Python virtual environments** using `sys`, `os`, and `site` modules
- Understanding the difference between global and isolated package installation paths
- Managing external dependencies with both **pip** (`requirements.txt`) and **Poetry** (`pyproject.toml`)
- Using **numpy**, **pandas**, and **matplotlib** to simulate, process, and visualize Matrix data
- Handling missing dependencies gracefully with descriptive error messages and fallback instructions
- Loading and managing **environment variables** using `os.environ` and the `python-dotenv` library
- Using `.env` files for development configuration while keeping secrets out of version control

---

## Key Python Concepts

### Virtual Environments
- `sys.prefix` vs `sys.base_prefix` are used to detect whether a virtual environment is active
- `site.getsitepackages()` reveals where packages are installed — different inside vs outside a venv

### Package Management: pip vs Poetry
- `requirements.txt` lists dependencies for pip; installed via `pip install -r requirements.txt`
- `pyproject.toml` is Poetry's configuration file; manages versions, metadata, and lock files
- `importlib.util.find_spec()` allows runtime detection of whether a package is available
- Poetry adds reproducibility through `poetry.lock`, ensuring consistent installs across environments

### Environment Variables & `.env` Files
- `python-dotenv`'s `load_dotenv()` reads key-value pairs from a `.env` file into `os.environ`
- Shell-level variables override `.env` values — useful for production deployments
- A `.env.example` file documents expected variables without exposing real secrets
- `.env` must be listed in `.gitignore` — committing secrets to version control is a critical security risk

### Package Architecture
- Each exercise lives in its own directory (`ex0/`, `ex1/`, `ex2/`)
- Test scripts (`construct.py`, `loading.py`, `oracle.py`) live inside their respective exercise folders
- `ex1` depends on an active virtual environment from `ex0`; `ex2` builds the configuration layer on top

---

## Project File Tree

```
.
|-- ex0
|   └── construct.py
|-- ex1
|   |-- loading.py
|   |-- requirements.txt
|   └── pyproject.toml
|-- ex2
|   |-- oracle.py
|   |-- .env.example
|   └── .gitignore
```

---

## Exercise Summary

| Part | File | Concepts |
|------|------|----------|
| 0 — Entering the Matrix | `construct.py` | Virtual environment detection, `sys`/`os`/`site` modules, global vs isolated package paths |
| 1 — Loading Programs | `loading.py` | pip vs Poetry, `numpy`/`pandas`/`matplotlib`, dependency detection, `requirements.txt`, `pyproject.toml` |
| 2 — Accessing the Mainframe | `oracle.py` | Environment variables, `python-dotenv`, `.env` files, dev/prod configuration, secrets management |