# Screen shots to add

The screen tool timed out. The report has saved output views and spaces
for the VS Code captures below. Use only your own screen shots.

## Lab 1

1. Show the file tree in VS Code: app.py, students.py, utils/helpers.py,
   requirements.txt, and README.md.
2. Show the GitHub repo as Private and the v1.0 tag.
3. Show main, dev, feature/student-statistics, and maint/documentation.
4. Show the main protection result. Do not say it is on if GitHub blocks it.

## Lab 2

1. Open students.py at v1.0 for the before shot.
2. Open students.py at v1.1 for the after shot. Show the empty-list check,
   validate_students, and the comments.
3. On maintenance, run python app.py.
4. Run this empty-list check:

```powershell
python -c "from students import show_students; show_students([])"
```

5. Show git branch and git log --oneline --decorate -6.

## Lab 3

In the separate stock repo, on dev, show:

```powershell
python app.py
git log --oneline
git log --graph --oneline --decorate --all
git log --pretty=format:"%h | %an | %ad | %s" --date=iso-strict
git branch --all
git tag -n
```

Also show changelog.txt and STATUS_ACCOUNTING.md.

## Lab 4

1. Show docs/diagrams/before.png and after.png.
2. Show the lab4 file tree in VS Code.
3. Open lab4/data/school.db in a SQLite viewer. Show both tables.
4. On a PC with Docker Desktop, run:

```powershell
cd lab4
docker compose up --build -d --wait
docker compose ps
python verify.py http://127.0.0.1:8080
docker compose restart
python verify.py http://127.0.0.1:8080 --after-restart
```

5. Open http://127.0.0.1:8080/ and /students.

The GitHub Docker run is saved at:
https://github.com/LOYERINC/scm-student-manager/actions/runs/42897959582
That is a runner test, not a local Docker Desktop run.
