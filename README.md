# Student Score Manager

This app shows student names and scores. It is used for Lab 1 and Lab 2.

## Run the app

Use Python 3.12 or later.

```powershell
python app.py
```

No extra packages are needed.

## Files

- app.py starts the app.
- students.py holds the list, checks the data, and shows the scores.
- utils/helpers.py finds the highest, lowest, average, and median scores.
- requirements.txt states which Python version to use.
- tests/test_helpers.py holds the checks from Lab 1.
- output/pdf/ holds the lab reports.

## Lab 2 changes

- Corrective Maintenance: an empty list shows "No students found."
- Adaptive Maintenance: math.isfinite helps check that scores are valid.
- Perfective Maintenance: a clear score table and the median score.
- Preventive Maintenance: small functions, comments, and docstrings.

The sample scores give highest 94, lowest 68, average 80, and median 81.

The Lab 2 code is on the maintenance branch. Its tag is v1.1.
The code uses Python 3.12 features or older. It was run on Python 3.13.3.

Repo: https://github.com/LOYERINC/scm-student-manager/tree/maintenance

The repo is private. GitHub Pro is needed to protect main in this private
repo. There are no group members to add yet.
