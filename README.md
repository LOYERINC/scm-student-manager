# SEN 401

## Where each lab is saved

- main and v1.0: the first student app for Lab 1.
- maintenance and v1.1: the student app after Lab 2 fixes.
- reengineering: the Lab 4 app in this file tree.
- Lab 3 has its own repo: https://github.com/LOYERINC/scm-inventory-manager/tree/dev

## What each Lab 4 file does

| File | Job |
|---|---|
| app.py | Runs the app on port 8080. Sends requests to the data service. |
| database.py | Runs the data service on port 8000. Handles reads and writes. |
| models.py | Checks names, scores, quantities, and prices. |
| controllers.py | Finds score results and total stock value. Passes checked rows to storage. |
| storage.py | Opens SQLite. Makes tables. Reads and saves rows. |
| migrate.py | Checks the CSV rows and loads them into SQLite once. |
| utils.py | Sends JSON replies for both services. |
| students.csv | Holds the student names and scores to load. |
| inventory.csv | Holds item names, quantities, and prices to load. |
| school.db | A saved copy of the SQLite data. |
| Dockerfile.app | Tells Docker how to build the app service. |
| Dockerfile.database | Tells Docker how to build the data service. |
| docker-compose.yml | Starts both services, joins them, checks them, and keeps the data volume. |
| requirements.txt | States the Python version. No extra Python packages are needed. |
| README.md | This file explains the project and how to run it. |
| report.pdf | The one report for Labs 1 to 4, with notes and screen shots. |
| .gitignore | Tells Git to skip local settings and files made when Python runs. Optional setup file. |
| .gitattributes | Tells Git the PDF, image, and database files are not plain text. Optional setup file. |
| .dockerignore | Skips Python cache files and school.db during a Docker build. Optional setup file. |

Docker keeps its live SQLite data in the school-data volume.
school.db in the repo is a saved copy. The live app reads and writes
through the data service.

## Run Lab 4

Use Docker Desktop and Docker Compose:

```powershell
docker compose up --build -d --wait
docker compose ps
```

Open http://127.0.0.1:8080/ for the results.
Use /students and /inventory to read rows. Send a JSON POST to either
path to add or edit a row. /health checks that the data service is ready.

```powershell
docker compose down
```

This stops the services and keeps the saved data volume.
The local Docker run passed on 11 November 2026. Both services were
healthy. Reads, writes, bad-data checks, and a restart check passed.

## Which screen shots does the guide ask for?

| Lab | Shots named in the guide |
|---|---|
| 1 | File tree and Git commit history. |
| 2 | Code before and after the fixes; branch and commit history; console output. The guide names VS Code too. |
| 3 | git log --oneline; git log --graph; branch structure and commit history. |
| 4 | Module diagram; new file tree; SQLite data or running FastAPI endpoints. We chose SQLite. |

Lab 4 also asks for running containers and a working app. The local
Docker Compose shot shows both services running. The app result shot
helps show that the app works. The guide does not name one exact Docker
screen or command for that proof.

The Lab 1 Private badge, GitHub branch page, release page, and protection
warning are extra proof shots. They are useful, but are not named as
required shots. No photos or AI-made pictures are needed.

## Still open

Main protection is not active. GitHub blocked it on this private Free
repo. Task roles and the office-hour booking still need to be stated.
