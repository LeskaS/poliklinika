
from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import SQLModel, Session, select, text
from typing import List
from contextlib import asynccontextmanager
from database import engine, create_db_and_tables
from db_requests import DatabaseRequests
from models import *

@asynccontextmanager
async def lifespan(app: FastAPI):
   

    create_db_and_tables()

    
    db = DatabaseRequests()
    with Session(engine) as session:
        if not session.exec(select(Patient)).first():
            db._init_data(session)

    yield

app = FastAPI(
    title="Поликлиника API",
    description="API для управления системой поликлиники",
    version="1.0.0",
    lifespan=lifespan
)


db_requests = DatabaseRequests()

#пациенты
@app.get("/patients", response_model=List[Patient])
async def get_all_patients():
    """Получить всех пациентов"""
    return db_requests.get_all_patients()

@app.get("/patients/{patient_id}", response_model=Patient)
async def get_patient(patient_id: int):
    """Получить пациента по ID"""
    patient = db_requests.get_patient_by_id(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Пациент не найден")
    return patient

@app.post("/patients", response_model=Patient)
async def create_patient(patient: PatientCreate):
    """Создать нового пациента"""
    return db_requests.create_patient(patient.dict())

@app.put("/patients/{patient_id}", response_model=Patient)
async def update_patient(patient_id: int, patient: PatientCreate):
    """Обновить данные пациента"""
    updated_patient = db_requests.update_patient(patient_id, patient.dict())
    if not updated_patient:
        raise HTTPException(status_code=404, detail="Пациент не найден")
    return updated_patient

@app.delete("/patients/{patient_id}")
async def delete_patient(patient_id: int):
    """Удалить пациента"""
    success = db_requests.delete_patient(patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Пациент не найден")
    return {"message": "Пациент удален"}

#врачи
@app.get("/doctors", response_model=List[Doctor])
async def get_all_doctors():
    """Получить всех врачей"""
    return db_requests.get_all_doctors()

@app.get("/doctors/{doctor_id}", response_model=Doctor)
async def get_doctor(doctor_id: int):
    """Получить врача по ID"""
    doctor = db_requests.get_doctor_by_id(doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Врач не найден")
    return doctor

@app.get("/doctors/specialization/{specialization}", response_model=List[Doctor])
async def get_doctors_by_specialization(specialization: str):
    """Получить врачей по специализации"""
    return db_requests.get_doctors_by_specialization(specialization)

@app.post("/doctors", response_model=Doctor)
async def create_doctor(doctor: DoctorCreate):
    """Создать нового врача"""
    return db_requests.create_doctor(doctor.dict())

#запись на приём
@app.get("/appointments", response_model=List[Appointment])
async def get_all_appointments():
    """Получить все записи на прием"""
    return db_requests.get_all_appointments()

@app.get("/appointments/patient/{patient_id}", response_model=List[Appointment])
async def get_appointments_by_patient(patient_id: int):
    """Получить записи пациента"""
    return db_requests.get_appointments_by_patient(patient_id)

@app.get("/appointments/doctor/{doctor_id}", response_model=List[Appointment])
async def get_appointments_by_doctor(doctor_id: int):
    """Получить записи врача"""
    return db_requests.get_appointments_by_doctor(doctor_id)

@app.post("/appointments", response_model=Appointment)
async def create_appointment(appointment: AppointmentCreate):
    """Создать новую запись на прием"""
    return db_requests.create_appointment(appointment.dict())

@app.put("/appointments/{appointment_id}/status")
async def update_appointment_status(appointment_id: int, status: str):
    """Обновить статус записи"""
    appointment = db_requests.update_appointment_status(appointment_id, status)
    if not appointment:
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return appointment

# обследования
@app.get("/examinations", response_model=List[Examination])
async def get_all_examinations():
    """Получить все обследования"""
    return db_requests.get_all_examinations()

@app.post("/examinations", response_model=Examination)
async def create_examination(examination: ExaminationCreate):
    """Создать новое обследование"""
    return db_requests.create_examination(examination.dict())

#мед карты
@app.get("/medical-records", response_model=List[MedicalRecord])
async def get_all_medical_records():
    """Получить все медицинские карты"""
    return db_requests.get_all_medical_records()

@app.get("/medical-records/patient/{patient_id}", response_model=MedicalRecord)
async def get_medical_record_by_patient(patient_id: int):
    """Получить медкарту пациента"""
    medical_record = db_requests.get_medical_record_by_patient(patient_id)
    if not medical_record:
        raise HTTPException(status_code=404, detail="Медицинская карта не найдена")
    return medical_record

@app.post("/medical-records", response_model=MedicalRecord)
async def create_medical_record(medical_record: MedicalRecordCreate):
    """Создать новую медицинскую карту"""
    return db_requests.create_medical_record(medical_record.dict())

#эндпоинты
@app.get("/")
async def read_root():
    return {"message": "Поликлиника API работает!", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "database": "connected"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)