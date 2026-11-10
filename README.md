# Student Score Manager

A modular Python demonstration for Lab 1: SCM Setup and Baseline Creation.
Sample records are fictional. Requires Python 3.10 or later and Git.

## Run and verify

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
python -m unittest discover -s tests -v
```

Expected statistics: highest 94, lowest 68, average 80.00.
No external runtime packages are needed.

## Structure

```text
app.py                    Console entry point and formatted output
students.py               List of student names and numeric scores
utils/__init__.py         Utility package marker
utils/helpers.py          Highest, lowest and average calculations
tests/test_helpers.py     Statistics and invalid-input checks
requirements.txt          Explicit dependency declaration
RELEASE_NOTES.md          Baseline v1.0 release notes
docs/SCM_WORKFLOW.md       Branching, review and publishing procedure
output/pdf/               Generated laboratory report
```

Helpers reject empty data and scores outside 0-100. Missing score fields
raise KeyError. Each helper returns a numeric statistic.

## SCM workflow

`main` is the stable branch; `dev` is the integration branch.
`feature/student-statistics` and `maint/documentation` are initial examples
of the `feature/*` and `maint/*` naming patterns. Git cannot create a branch
whose literal name contains `*`. All initial branches share the v1.0 baseline.
See [SCM workflow](docs/SCM_WORKFLOW.md) for publishing and review steps.

Private repository: https://github.com/LOYERINC/scm-student-manager

Published release: https://github.com/LOYERINC/scm-student-manager/releases/tag/v1.0

All four branches and v1.0 are pushed. GitHub rejected main protection with
HTTP 403: this private repository requires GitHub Pro for protection.
Collaborator invitations await group members' GitHub usernames.
