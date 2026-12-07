from fastapi import FastAPI

from .routers import patients

app = FastAPI(title="Patient API")
app.include_router(patients.router)


@app.get("/")
def root():
    return {"message": "Hello FastAPI"}


@app.get("/about")
def about():
    return {"message": "about page"}
