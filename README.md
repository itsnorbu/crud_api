# Patient API

FastAPI service for managing patient records (JSON-file storage).

## Run
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Docs: http://127.0.0.1:8000/docs

## Layout
    app/
      main.py            app creation + root routes
      schemas.py         Pydantic models (Patient, PatientUpdate)
      storage.py         load_data / save_data for data/database.json
      routers/patients.py  /patient, /sort, /create, /edit, /delete
    data/database.json   patient data
    legacy/              unused SQLAlchemy Item model (models.py, items.py)
