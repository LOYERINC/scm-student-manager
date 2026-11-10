# SEN 401 - Labs 1 to 4

## Labs 1 and 2

Repo: https://github.com/LOYERINC/scm-student-manager

- v1.0 holds the first student app.
- maintenance and v1.1 hold the Lab 2 app.
- app.py starts it. students.py holds the data and checks it.
- utils/helpers.py finds the highest, lowest, average, and median scores.

```powershell
python app.py
```

Use Python 3.12 or later. No extra packages are needed.
The final simple code was run on Python 3.13.3.

## Lab 3

This is a new, separate repo:
https://github.com/LOYERINC/scm-inventory-manager/tree/dev

The local copy is in lab3-inventory. It has its own Git history.
The dev branch holds the maintenance work. Its release tag is v1.0.

## Lab 4

The refactored code is in lab4 on reengineering:
https://github.com/LOYERINC/scm-student-manager/tree/reengineering/lab4

```powershell
cd lab4
docker compose up --build -d --wait
```

Open http://127.0.0.1:8080/ for the results.
See lab4/README.md for the read and write steps.
The Docker run passed on a GitHub runner. Docker Desktop is not installed
on this laptop, so the local Docker run still needs to be done.

## Report

output/pdf/sen401-labs-report.pdf joins all four labs in one file.
docs/DESIGN_NOTES.md has the Lab 4 notes and function list.
docs/diagrams has the before and after pictures.
docs/screenshots has browser views of saved code and command output.
The screen tool could not take VS Code captures. The report has spaces
for those real captures. No browser view is called a VS Code screenshot.

## Details still needed

- Group names, matric numbers, and each person's task.
- The group leader's office-hour booking and the link for the group.
- Main protection: GitHub rejected this on the Free private repo.
  GitHub Pro is needed to turn it on while keeping the repo private.
