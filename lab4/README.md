# Lab 4 - Re-engineering and Migration

This app uses the student data from Lab 2 and stock data from Lab 3.
The CSV files are copies of those lists. migrate.py moves them to SQLite.
The database service keeps the data. The app service calls it over HTTP.
Both services use the Python standard library.

## Run with Docker Compose

```powershell
cd lab4
docker compose up --build -d --wait
docker compose ps
```

Open http://127.0.0.1:8080/ for the results.
Use /students and /inventory to read the data.
Send a JSON POST to /students or /inventory to add or edit a row.

The SQLite file stays in the school-data volume when the containers stop.
The CSV load runs once, so it will not undo later changes.

```powershell
docker compose down
```

This stops the app and keeps the data volume.
Do not add -v unless you want to remove that data.

## Files

- models.py checks each row.
- storage.py reads and writes SQLite.
- migrate.py loads the CSV files once.
- controllers.py finds score and stock results.
- database.py serves the saved data.
- app.py passes user requests to the data service.
- utils.py sends JSON replies.
- Dockerfile.app and Dockerfile.database build the two services.
- docker-compose.yml starts them on one network.
