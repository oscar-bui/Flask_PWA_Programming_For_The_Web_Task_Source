# Risk of Rain 2 common-item catalogue

## Run in VS Code

Open this folder, then use a terminal:

```sh
python -m pip install -r requirements.txt
python main.py
```

Open http://127.0.0.1:5000/ in your browser. 
## Structure

### - main.py - Flask routes and request handling.
### - database_manager.py - Database queries, filtering and sorting.
### - database/ - SQLite database, CSV data and SQL schema.
### - templates/ - HTML templates.
### - static/ - CSS, JavaScript and PWA configuration.
### - tests/ - Automated database tests.