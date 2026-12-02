# Contributing

## Setup

    git config core.hooksPath .githooks   # turn on the pre-commit hook
    uv sync                               # create the environment from pyproject.toml / uv.lock
    uv run pytest -q                      # fast tests
    uv run ruff check .                   # lint

## Branches

`feat/`, `exp/`, `write/`, `fix/`, `docs/`, `chore/`. Small docs only changes go straight on `main`.

## Commits

One Conventional Commit per milestone, e.g. `feat(split): ticket group split with leakage test`.
Stage explicit paths (`git add path/to/file`), never `git add .`.

## Pull request checklist

- [ ] Spec accepted and linked
- [ ] `uv run pytest -q` and `uv run ruff check .` pass
- [ ] `/check verify` report in `docs/reviews/`
- [ ] Claim features: fresh model `/check review` done
- [ ] `context/progress-tracker.md`, `docs/whats-built.md` and `docs/learning-log.md` updated
