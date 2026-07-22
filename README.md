# full-stack

Cookiecutter template for a production-ready Python project scaffold with code quality tooling, Docker, and CI/CD.

## Usage

```sh
pip install cookiecutter
cookiecutter gh:repolens-ai/full-stack
```

## Features

- Python project skeleton with `pipenv` for dependency management
- Code quality: `black`, `isort`, `flake8`, `mypy`
- `pre-commit` hooks for automated linting on commit/push
- `pytest` with 100% coverage enforcement
- Multi-stage `Dockerfile` with non-root user
- GitHub Actions CI: lint, type-check, test, build Docker image
- GitHub Actions CD: publish Docker image to GHCR on tags