# Patient Information Management System

A small API-based patient database project for demonstrating communication between a Python client, a FastAPI server, and an SQLite database. The client sends and retrieves records through HTTP; it does not connect directly to SQLite.

## Requirements

- Python 3.10 or later
- Windows PowerShell instructions below (the project can also be run from other Python environments)

## Setup

Run these commands from the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The virtual environment is stored in `.venv/` and excluded from Git.

## Start the API

From the project directory, activate the environment and run:

```powershell
python -m uvicorn main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) for the interactive API documentation. The root URL redirects to `/docs`. The database is accessed as `patients.db` relative to the project directory, so run the server from that directory.

## API endpoints

| Method | Path | Purpose | Successful response |
| --- | --- | --- | --- |
| `GET` | `/patients` | Return all patients as JSON | `200 OK` |
| `GET` | `/patients/{patient_id}` | Return one patient | `200 OK` |
| `POST` | `/patients` | Validate and add a patient from JSON | `201 Created` |

An unknown patient ID returns `404`; an existing ID on POST returns `409`; invalid request data returns `422`.

Example POST body:

```json
{
  "patient_id": 3001,
  "patient_name": "Sample Patient",
  "age": 35,
  "gender": "Female",
  "blood_group": "A+",
  "city": "Kathmandu",
  "admission_date": "2026-12-20",
  "department": "Cardiology",
  "diagnosis": "Hypertension",
  "admission_type": "Scheduled",
  "length_of_stay_days": 2,
  "bill_amount_npr": 15000,
  "status": "Under Treatment"
}
```

## Python client and analysis

With the API server running:

- Open `Clients.ipynb` in VS Code, select the project's `.venv` Python kernel, and run the cells from top to bottom. The notebook submits a sample patient, retrieves records as JSON, converts them to a Pandas DataFrame, and demonstrates filtering, grouping, and summary calculations. Each full run adds a new sample patient.
- Or run the analysis script from a terminal:

  ```powershell
  python analysis.py
  ```

  It retrieves the API data, prints summaries, and displays charts.

## Database and project files

- `main.py` - FastAPI application and patient endpoints.
- `Database.py` - creates the patients table and loads `hospital_patients_synthetic.csv`.
- `patients.db` - SQLite database used by the API.
- `hospital_patients_synthetic.csv` - sample patient data.
- `Clients.ipynb` - HTTP client and Pandas demonstration.
- `analysis.py` - API-based analysis and visualizations.
- `check_db.py` - prints database location, tables, and patient count.
- `requirements.txt` - Python package dependencies.

The existing database and sample data are included. To rebuild the database from the CSV, run `python Database.py` from the project directory. **This script drops and recreates the `patients` table, deleting records previously added through the API. Back up `patients.db` first if you need to keep those records.**
