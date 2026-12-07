from fastapi import APIRouter, HTTPException, Path, Query
from fastapi.responses import JSONResponse

from ..schemas import Patient, PatientUpdate
from ..storage import load_data, save_data

router = APIRouter(tags=["patients"])


@router.get("/patient/{patient_id}")
def view_patient(
    patient_id: str = Path(..., description="ID of the patient in the DB", examples=["P001"]),
):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")


@router.get("/sort")
def sort_patients(
    sort_by: str = Query(..., description="Sort on the basis of height, weight or bmi"),
    order: str = Query("asc", description="Sort in ascending or descending order"),
):
    valid_fields = ["height", "weight", "bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid field, select from {valid_fields}")

    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order, select asc or desc")

    data = load_data()
    return sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=(order == "desc"))


@router.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exists")

    data[patient.id] = patient.model_dump(exclude={"id"})
    save_data(data)

    return JSONResponse(status_code=201, content={"message": "patient created successfully"})


@router.put("/edit/{patient_id}")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    existing_patient_info = data[patient_id]

    # exclude_unset: only apply fields the client actually sent
    updates = patient_update.model_dump(exclude_unset=True)
    existing_patient_info.update(updates)

    # Rebuild through Patient so bmi + verdict are recomputed
    existing_patient_info["id"] = patient_id
    patient_obj = Patient(**existing_patient_info)
    data[patient_id] = patient_obj.model_dump(exclude={"id"})

    save_data(data)

    return JSONResponse(status_code=200, content={"message": "patient updated"})


@router.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    del data[patient_id]
    save_data(data)

    return JSONResponse(status_code=200, content={"message": "patient deleted"})
