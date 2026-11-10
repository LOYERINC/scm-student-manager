# SEN 401

# Software Configuration Management
and Maintenance

## Group Report: Labs 1 to 4

### Group details

| Name | Matric number | Task done |
| --- | --- | --- |
| To be added | To be added | To be added |
| To be added | To be added | To be added |
| To be added | To be added | To be added |

Add the real group names and task roles before this report is handed in. No group members have been set yet.

### Repos

Labs 1, 2 and 4: github.com/LOYERINC/scm-student-manager
Lab 3: github.com/LOYERINC/scm-inventory-manager

### Items still needed

The group leader must book an office hour and share the link for the Week 10 to Week 12 presentation. Add that link here: ____________________

Main protection is blocked by the GitHub plan. Docker Desktop is not on this laptop. The Docker test was done on a GitHub runner. Real VS Code captures are still needed. Some figures below show saved code or command output in a browser; they are marked as such.


---

## Lab 1: SCM Setup & Baseline Creation

### Purpose

Set up a small Python app with Git. Put the files in a private GitHub repo. Save the first working code with the v1.0 tag.

### Steps taken

Made the files below. Ran the app. Saved the files with Git. Made main, dev, feature/student-statistics, and maint/documentation. Pushed the code and v1.0 tag. Added release notes. The * in feature/* and maint/* means more branch names can use those starts.

| File | What it does |
| --- | --- |
| app.py | Starts the app. |
| students.py | Holds student names and scores. |
| utils/helpers.py | Finds the highest, lowest, and average scores. |
| requirements.txt | States that no extra packages are needed. |
| README.md | Shows the file list and how to run the app. |

Figure 1. Files at v1.0. Browser view of saved git ls-tree output.

![Figure 1. Files at v1.0. Browser view of saved git ls-tree output.](screenshots/lab1-files.png)

[Screen shot space: Add a VS Code shot of the Lab 1 file tree.]


---

## Lab 1: Git and GitHub

Figure 2. Saved Git history, branches, and tags shown in a browser. Later branches also appear in this current view.

![Figure 2. Saved Git history, branches, and tags shown in a browser. Later branches also appear in this current view.](screenshots/lab1-history.png)

```powershell
git add .
git commit -m "Create modular student manager and document SCM workflow"
git branch dev
git branch feature/student-statistics
git branch maint/documentation
git tag -a v1.0 -m "Baseline v1.0"
git push origin main dev feature/student-statistics maint/documentation
git push origin v1.0
```

### Results and issues

The private repo and v1.0 release exist. The app gives highest 94, lowest 68, and average 80. GitHub returned HTTP 403 when main protection was set: a private repo needs GitHub Pro for this rule. The rule is not on. No group members have been given, so none were added.

[Screen shot space: Add a GitHub shot of the private repo, branches, and v1.0 release.]


---

## Lab 2: Software Maintenance

### Introduction

The task improves students.py and the app that uses it. The first file held a plain list. The new file keeps that list and adds small functions.

### Corrective Maintenance

The old app asked for a highest score even when the list was empty. This caused an error. show_students now checks the list first and shows "No students found."

### Adaptive Maintenance

validate_students checks names and scores. It uses math.isfinite from the Python standard library. Names must have text. Scores must be numbers from 0 to 100. The code uses tools in Python 3.12 and later.

### Perfective Maintenance

The output is a clear table. The app also finds the median, which is the middle score when the scores are put in order.

### Preventive Maintenance

Small functions split the work. validate_students checks the data. show_students shows it. Comments and docstrings explain the steps.

Figure 3. The old students.py at v1.0. Browser view of saved source.

![Figure 3. The old students.py at v1.0. Browser view of saved source.](screenshots/lab2-before.png)


---

## Lab 2: New Code and Output

Figure 4. The new students.py. Browser view of the final simple source.

![Figure 4. The new students.py. Browser view of the final simple source.](screenshots/lab2-after.png)

[Screen shot space: Add a VS Code shot of students.py. Show validate_students and the empty-list check.]

### Code changes

app.py now calls show_students. utils/helpers.py has median_score. students.py keeps the same list format as Lab 1. No student class or extra package is used.


---

## Lab 2: Checks and Git

Figure 5. Browser view of real app output and the empty-list check.

![Figure 5. Browser view of real app output and the empty-list check.](screenshots/lab2-output.png)

Figure 6. Browser view of saved maintenance branch commits.

![Figure 6. Browser view of saved maintenance branch commits.](screenshots/lab2-history.png)

```powershell
git switch maintenance
python app.py
python -c "from students import show_students; show_students([])"
git log --oneline --decorate -6
git push origin maintenance
git push origin v1.1
```

### Results & Observations

Highest is 94, lowest is 68, average is 80, and median is 81. An empty list is safe. Bad names and scores are blocked. The final simple code ran on Python 3.13.3. Earlier extra work was removed in later commits. v1.1 was updated to point to the simple code.

### Conclusion

The checks stop bad data from being used. Small functions make the code easier to change. Git shows each change and saves the release.


---

## Lab 3: Status Accounting & Auditing

### Purpose and setup

A new Git repo holds a stock app. inventory.py has item_name, quantity, and price. app.py shows the total stock value. utils/helpers.py checks the data and finds the total. The repo has README.md and requirements.txt.

### Maintenance tasks

| Type | Change |
| --- | --- |
| Corrective Maintenance | Changed quantity + price to quantity x price. |
| Adaptive Maintenance | Used Decimal, a standard Python library tool, for money sums. |
| Perfective Maintenance | Added a clear stock table and two decimal places. |
| Preventive Maintenance | Split price checks, item checks, and the sum into small functions. Added docstrings and comments. |

The first stock app was made for this lab with the sum error so the fix could be shown. It was not supplied as a separate starter file.

Figure 7. Stock output from dev, shown in a browser view.

![Figure 7. Stock output from dev, shown in a browser view.](screenshots/lab3-output.png)

The value is 10 x 500 + 20 x 100 + 3 x 5000 = 22000. An empty list gives zero. The saved release tag is v1.0 in the new stock repo.


---

## Lab 3: Logs, Branches, and Releases

Figure 8. Commits, names, and dates from git log. Browser view of real saved output.

![Figure 8. Commits, names, and dates from git log. Browser view of real saved output.](screenshots/lab3-log.png)

Figure 9. Branch graph and tags from the stock repo. Browser view of real saved output.

![Figure 9. Branch graph and tags from the stock repo. Browser view of real saved output.](screenshots/lab3-graph.png)

```powershell
git switch -c dev
git log --oneline
git log --graph --oneline --decorate --all
git log --pretty=format:"%h | %an | %ad | %s" --date=iso-strict
git tag -a v1.0 -m "Lab 3 stock maintenance complete"
git push origin main dev v1.0
```

changelog.txt saves the commits, authors, and dates. main holds the first app. dev holds the maintenance work. v1.0 marks that work after all four tasks.


---

## Lab 3: Configuration Status Accounting

CSA is a record of the code state. It links each task to a commit and tracks branches and releases.

| Task | Commit | Change |
| --- | --- | --- |
| Corrective Maintenance | 4f6d6a9 | multiply quantity by price |
| Adaptive Maintenance | ee84f08 | use Decimal for money sums |
| Perfective Maintenance | 27ccbe2 | show a clear stock table |
| Preventive Maintenance | b8c2a02 | split data checks into small functions |

### Audit steps

Checked the total by hand and ran the app. Matched each task to its named commit. Checked that dev and main exist. Checked that v1.0 points to the finished maintenance work. Saved the results in STATUS_ACCOUNTING.md.

```powershell
git log --pretty=format:"%h | %an | %ad | %s" --date=iso-strict > changelog.txt
git branch --all
git tag -n
```

### Results and challenges

The sum is now right. Decimal keeps the money sums exact. Four separate commits make the tasks easy to find. The saved change log stops just before the CSA note commit, since a note cannot include its own later commit.

### Conclusion

CSA helps the group see what changed and which release has that change. Git logs make this easy to check.

[Screen shot space: Add a real terminal shot of git log --oneline and git log --graph.]


---

## Lab 4: Reverse Engineering

The Lab 2 and Lab 3 files were read before the change. Their functions and classes are listed in docs/DESIGN_NOTES.md.

Figure 10. Old module links. Arrows show imports.

![Figure 10. Old module links. Arrows show imports.](diagrams/before.png)

The student file mixed stored data, checks, and output. The stock app also used a fixed list. Data edits needed a code edit. These were the main areas to improve.

Figure 11. New module links and data flow. Shared JSON reply code is in utils.py.

![Figure 11. New module links and data flow. Shared JSON reply code is in utils.py.](diagrams/after.png)

The new app calls a data service. That service reads and writes SQLite. Data checks and score sums are in their own files.


---

## Lab 4: Refactor & Modularize

Figure 12. New Lab 4 file list shown in a browser view.

![Figure 12. New Lab 4 file list shown in a browser view.](screenshots/lab4-files.png)

| Module | Functions or classes |
| --- | --- |
| models.py | student_record(), stock_record() |
| storage.py | connect(), create_tables(), read_records(), save_record() |
| migrate.py | migrate() |
| controllers.py | summary(), save() |
| utils.py | send_json() |
| database.py | DataHandler: do_GET(), do_POST() |
| app.py | AppHandler: forward(), do_GET(), do_POST() |

models.py checks the data. storage.py is the one file that runs SQL. controllers.py finds the results. utils.py sends JSON replies for both services. This follows DRY: shared code is kept in one place. The files have type hints and docstrings.

[Screen shot space: Add a VS Code shot of the lab4 folder and modules.]


---

## Lab 4: Migrate Data/API

### Chosen route: CSV to SQLite

The Lab 2 and Lab 3 lists were saved as students.csv and inventory.csv. migrate.py reads these files, checks each row, and moves the rows into SQLite. The two lists are saved in one step. A saved mark stops the CSV load from running again on each restart.

Figure 13. Rows queried from the SQLite file saved by the Docker run. Browser view of real query output.

![Figure 13. Rows queried from the SQLite file saved by the Docker run. Browser view of real query output.](screenshots/lab4-sqlite.png)

The file lab4/data/school.db has five students and three stock items. The SQLite integrity check returned ok. The data service can read and write both tables. The app calls it over HTTP so the two Docker services can talk.

Figure 14. Real local app /summary response in a browser, with larger text.

![Figure 14. Real local app /summary response in a browser, with larger text.](screenshots/lab4-live-summary.png)

The data still gives highest 94, lowest 68, average 80, median 81, and stock value 22000. The running app was also checked with a saved edit and a restart.


---

## Lab 4: Docker Compose Deployment

Two Dockerfiles build the app and data services. docker-compose.yml joins them on one network. A named volume keeps SQLite data when containers stop. Health checks wait for the data service to be ready.

```powershell
cd lab4
docker compose up --build -d --wait
docker compose ps
python verify.py http://127.0.0.1:8080
docker compose restart
python verify.py http://127.0.0.1:8080 --after-restart
docker compose down
```

Figure 15. Both containers healthy on the GitHub runner. Browser view of saved docker compose ps output.

![Figure 15. Both containers healthy on the GitHub runner. Browser view of saved docker compose ps output.](screenshots/lab4-docker.png)

Figure 16. Read, write, and restart checks passed on the runner. Browser view of saved log output.

![Figure 16. Read, write, and restart checks passed on the runner. Browser view of saved log output.](screenshots/lab4-checks.png)

### Results and limit

The images built and both services ran. Reads and writes passed. Bad data was blocked. A changed score stayed after restart, then was set back to its sample value. The test ran on GitHub, not Docker Desktop on this laptop. Docker Desktop is missing here, so a local container run is still needed.

Run link: GitHub Docker run 42897959582. Logs and the SQLite file were saved from this run.


---

## Final Notes

### Challenges and solutions

| Issue | Action or result |
| --- | --- |
| Empty student list | Added an empty-list check. |
| Wrong stock sum | Used quantity times price. |
| Data held in Python lists | Moved copies through CSV into SQLite. |
| Data service startup | Added Docker health checks. |
| No Docker Desktop here | Ran the container check on GitHub. Local run is still needed. |
| Screen tool timed out | Saved true output views. Left spaces for real screen shots. |
| Private main protection blocked | Kept the repo private. The rule is still off. |
| No group details yet | Left names, matric numbers, and task roles blank. |

### Before submission

Add the group details and task roles. Book the office hour and share its link. Add real VS Code and terminal screen shots in the marked spaces. Run Docker Compose on a PC with Docker Desktop. Ask the lecturer how to handle the private-repo protection limit if the account cannot use GitHub Pro.

### Conclusion

The four labs show how to save code, fix bugs, track changes, move data, and run services in Docker. Git keeps each step so it can be checked later. All labs are joined in this one report.

### Tool notes

Python SQLite; Python Decimal; Docker Compose startup order; GitHub branch protection.
