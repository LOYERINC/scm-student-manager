# SEN 401

## Labs 1 and 2

The first student app is saved at v1.0.
The Lab 2 app is on maintenance and at v1.1.
Use that branch to run python app.py for the student scores.

## Lab 3

This task needs a new repo. It is here:
https://github.com/LOYERINC/scm-inventory-manager/tree/dev

## Lab 4

The Lab 4 files are at the top level on reengineering.

- app.py starts the app service.
- database.py starts the data service.
- models.py checks the data.
- controllers.py finds the results.
- storage.py reads and writes SQLite.
- migrate.py moves the CSV rows into SQLite.
- utils.py holds the shared reply code.
- students.csv and inventory.csv hold the source data.
- school.db is the saved SQLite file.
- The two Dockerfiles and docker-compose.yml run both services.

```powershell
docker compose up --build -d --wait
```

Open http://127.0.0.1:8080/ to see the results.
Use /students and /inventory to read rows or send JSON with POST to save a row.

```powershell
docker compose down
```

Use Python 3.12 or later. No extra packages are needed.
The Docker run passed on GitHub. A local Docker Desktop run is still needed.

report.pdf covers all four labs. It holds the notes, diagrams, and saved output.
Group details and real VS Code shots still need to be added.
Main protection is blocked by the private repo's GitHub Free plan.
