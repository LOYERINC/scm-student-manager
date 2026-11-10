# Reverse Engineering and Design Notes

## Before the change

Lab 2 app.py called students.py. That file held data, checks, and output.
Lab 3 app.py read inventory.py and called utils/helpers.py.
Both apps kept data in Python lists. A saved edit needed a code change.
Lab 2 data and output were tied to the same file. That made later changes harder.

## Changes made

- models.py checks data.
- storage.py is the one place that uses SQLite.
- controllers.py uses that data to find the results.
- migrate.py moves both CSV files into SQLite once.
- database.py serves the data to app.py.
- utils.py holds the shared JSON reply code (DRY).
- Both services have a Dockerfile. Docker Compose joins them.

The app uses HTTP because the task asks for containers that can talk to
one another. The data service owns the SQLite file. It is not FastAPI.
The chosen migration route is CSV to SQLite.

The CSV files were made from the Lab 2 and Lab 3 Python lists. The count
and values were checked before and after the move.

## Diagrams

- diagrams/before.png shows the old imports.
- diagrams/after.png shows the new data flow.
- utils.py sends JSON replies for app.py and database.py. It is left out
  of the data-flow picture to keep the arrows clear.

## Lab 2 functions and classes

- app.py: main().
- students.py: validate_students(), show_students().
- utils/helpers.py: _scores(), highest_score(), lowest_score(), average_score(), median_score().
## Lab 3 functions and classes

- app.py: main().
- inventory.py: data only.
- utils/helpers.py: item_price(), check_items(), total_stock_value().
## Lab 4 functions and classes

- app.py: AppHandler (class), AppHandler.forward(), AppHandler.do_GET(), AppHandler.do_POST().
- database.py: DataHandler (class), DataHandler.do_GET(), DataHandler.do_POST().
- controllers.py: summary(), save().
- models.py: student_record(), stock_record().
- storage.py: connect(), create_tables(), read_records(), save_record().
- migrate.py: migrate().
- utils.py: send_json().
