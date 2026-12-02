# CI/CD

This repository is a small project for learning and practising continuous integration with GitHub Actions. It contains a few pandas data utilities and tests, while the workflow automatically checks code quality and runs the tests whenever changes are pushed or a pull request is opened against `main` or `master`.

The workflow runs on Python 3.11 and 3.12. It installs the project dependencies, checks the code with Ruff, and runs the pytest suite. This provides a simple example of how GitHub Actions can catch linting issues and test failures across multiple Python versions.

## Run locally

From the repository root, activate the virtual environment and run the checks:

```bash
source .venv/bin/activate
ruff check .
ruff format --check .
pytest -v --tb=short
```
