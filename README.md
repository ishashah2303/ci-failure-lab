# ci-failure-lab

A deliberately broken Python project whose GitHub Actions workflows fail in
specific, known ways. It exists to generate **real** CI failure data for
[PipelineMedic](../pipeline-medic) — logs produced by actual runners, with the
timestamp prefixes, `##[group]` markers, ANSI codes, and exit-code lines that
hand-written test fixtures never get right.

Every workflow is labelled with the failure category PipelineMedic is expected
to assign, which makes this repository a **labelled evaluation set**: run the
workflows, analyse the runs, and compare predicted categories against the labels
in the table below.

## Failure catalogue

| Workflow | Job | Expected category | What breaks |
|---|---|---|---|
| `test-failure.yml` | `pytest` | `TEST_FAILURE` | One failing assertion (`assert 75.0 == 80.0`) among three passing tests |
| `dependency-failure.yml` | `unresolvable-version` | `DEPENDENCY_ERROR` | `pip install requests==99.99.99` — no such release |
| `dependency-failure.yml` | `missing-import` | `DEPENDENCY_ERROR` | `import yaml` when PyYAML was never installed |
| `lint-failure.yml` | `ruff` | `LINT_ERROR` | Six ruff violations across four rules (F401, F841, F601, N801) |
| `missing-env-var.yml` | `unset-variable` | `MISSING_ENV_VAR` | `DATABASE_URL` never set; raises at test time |
| `missing-env-var.yml` | `empty-secret` | `MISSING_ENV_VAR` | `${{ secrets.NONEXISTENT_SECRET }}` expands to an empty string |

Each workflow is scoped to a single category on purpose. A run that fails four
different ways at once is ambiguous to score; one category per run gives clean
labels.

`dependency-failure.yml` and `missing-env-var.yml` each contain two jobs because
the same category can look completely different in the logs. A classifier that
handles one but not the other is overfitted, and having both in the evaluation
set makes that visible.

## Verified behaviour

Confirmed locally before this repository was published:

```
tests/test_cart.py       1 failed, 3 passed    assert 75.0 == 80.0
tests/test_settings.py   2 failed              MissingConfigError: API_TOKEN is not set.
ruff check app/          6 errors              F401 x3, F841, F601, N801
```

## Setup

```bash
git init
git add .
git commit -m "Initial commit: intentionally failing CI workflows"
gh repo create ci-failure-lab --public --source=. --push
```

Pushing to `main` triggers all four workflows. They are also `workflow_dispatch`
enabled, so you can re-run any of them from the Actions tab to generate fresh
data without pushing a commit.

## Using the failures

Grab a run id from the Actions tab, then point PipelineMedic at it:

```bash
curl "http://localhost:8000/analyze/<your-username>/ci-failure-lab/<run_id>" | jq
```

To save a run as a permanent test fixture:

```bash
cd ../pipeline-medic
python scripts/capture_fixtures.py <your-username> ci-failure-lab <run_id> \
    --label pytest-assertion
```

## Do not "fix" this repository

The bugs are the product. `app/cart.py` has a real arithmetic error,
`app/lint_me.py` violates lint rules on purpose, and `requirements-broken.txt`
pins a version that does not exist. Dependabot and auto-formatters should be
kept away from this repository.
