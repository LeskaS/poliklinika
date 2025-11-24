
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum

SCHEMA_NAME = "Sorokina"


#статус записи на приём
class AppointmentStatus(str, Enum):
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

#регистратура
class Registry(SQLModel, table=True):
    __tablename__ = "registry"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    registry_id: Optional[int] = Field(default=None, primary_key=True)
    department_name: str = Field(max_length=100)
    work_schedule: Optional[str] = Field(default=None, max_length=100)
    phone: Optional[str] = Field(default=None, max_length=20)
    
    #связи
    employees: List["RegistryEmployee"] = Relationship(back_populates="registry")


#пациент
class Patient(SQLModel, table=True):
    __tablename__ = "patient"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    patient_id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str = Field(max_length=200)
    birth_date: Optional[str] = Field(default=None)
    insurance_policy_number: Optional[str] = Field(default=None, max_length=20, unique=True)
    phone: Optional[str] = Field(default=None, max_length=20)
    
    
    medical_records: List["MedicalRecord"] = Relationship(back_populates="patient")
    appointments: List["Appointment"] = Relationship(back_populates="patient")
    examinations: List["Examination"] = Relationship(back_populates="patient")

#врач
class Doctor(SQLModel, table=True):
    __tablename__ = "doctor"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    doctor_id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str = Field(max_length=200)
    specialization: Optional[str] = Field(default=None, max_length=100)
    work_schedule: Optional[str] = Field(default=None, max_length=100)
    contact_info: Optional[str] = Field(default=None, max_length=200)
    
    
    appointments: List["Appointment"] = Relationship(back_populates="doctor")
    examinations: List["Examination"] = Relationship(back_populates="doctor")

#Сотрудник регистратуры
class RegistryEmployee(SQLModel, table=True):
    __tablename__ = "registry_employee"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    employee_id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str = Field(max_length=200)
    position: Optional[str] = Field(default=None, max_length=100)
    registry_id: Optional[int] = Field(default=None, foreign_key="Sorokina.registry.registry_id")
    contact_info: Optional[str] = Field(default=None, max_length=200)
    
    
    registry: Optional[Registry] = Relationship(back_populates="employees")
    medical_records: List["MedicalRecord"] = Relationship(back_populates="created_by")
    appointments: List["Appointment"] = Relationship(back_populates="registered_by")

#мед карта
class MedicalRecord(SQLModel, table=True):
    __tablename__ = "medical_record"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    record_id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="Sorokina.patient.patient_id")
    created_by_employee_id: int = Field(foreign_key="Sorokina.registry_employee.employee_id")
    created_date: Optional[str] = Field(default_factory=lambda: datetime.now().isoformat())
    visit_history: Optional[str] = Field(default=None)
    diagnoses: Optional[str] = Field(default=None)
    examination_results: Optional[str] = Field(default=None)
    prescribed_medications: Optional[str] = Field(default=None)
    
    
    patient: Patient = Relationship(back_populates="medical_records")
    created_by: RegistryEmployee = Relationship(back_populates="medical_records")

#обследование
class Examination(SQLModel, table=True):
    __tablename__ = "examination"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    examination_id: Optional[int] = Field(default=None, primary_key=True)
    examination_type: str = Field(max_length=100)
    date_time: Optional[str] = Field(default=None)
    patient_id: int = Field(foreign_key="Sorokina.patient.patient_id")
    results: Optional[str] = Field(default=None)
    doctor_id: int = Field(foreign_key="Sorokina.doctor.doctor_id")
    
    
    patient: Patient = Relationship(back_populates="examinations")
    doctor: Doctor = Relationship(back_populates="examinations")

#запись на приём
class Appointment(SQLModel, table=True):
    __tablename__ = "appointment"
    __table_args__ = {'schema': SCHEMA_NAME}
    
    appointment_id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="Sorokina.patient.patient_id")
    doctor_id: int = Field(foreign_key="Sorokina.doctor.doctor_id")
    registered_by_employee_id: int = Field(foreign_key="Sorokina.registry_employee.employee_id")
    date_time: str
    status: str = Field(default="confirmed", max_length=20)
    
    
    patient: Patient = Relationship(back_populates="appointments")
    doctor: Doctor = Relationship(back_populates="appointments")
    registered_by: RegistryEmployee = Relationship(back_populates="appointments")




#Модели для создания ,обновления (без первичных ключей) что получаем(без айди) и показываем пользователю(с айди и всеми данными)

#когда создаем 
class RegistryCreate(SQLModel):
    department_name: str
    work_schedule: Optional[str] = None
    phone: Optional[str] = None

#когда запрашиваем информ
class RegistryRead(SQLModel):
    registry_id: int
    department_name: str
    work_schedule: Optional[str] = None
    phone: Optional[str] = None

class PatientCreate(SQLModel):
    full_name: str
    birth_date: Optional[str] = None
    insurance_policy_number: Optional[str] = None
    phone: Optional[str] = None

class PatientRead(SQLModel):
    patient_id: int
    full_name: str
    birth_date: Optional[str] = None
    insurance_policy_number: Optional[str] = None
    phone: Optional[str] = None

class DoctorCreate(SQLModel):
    full_name: str
    specialization: Optional[str] = None
    work_schedule: Optional[str] = None
    contact_info: Optional[str] = None

class DoctorRead(SQLModel):
    doctor_id: int
    full_name: str
    specialization: Optional[str] = None
    work_schedule: Optional[str] = None
    contact_info: Optional[str] = None

class RegistryEmployeeCreate(SQLModel):
    full_name: str
    position: Optional[str] = None
    registry_id: Optional[int] = None
    contact_info: Optional[str] = None

class RegistryEmployeeRead(SQLModel):
    employee_id: int
    full_name: str
    position: Optional[str] = None
    registry_id: Optional[int] = None
    contact_info: Optional[str] = None

class MedicalRecordCreate(SQLModel):
    patient_id: int
    created_by_employee_id: int
    visit_history: Optional[str] = None
    diagnoses: Optional[str] = None
    examination_results: Optional[str] = None
    prescribed_medications: Optional[str] = None

class MedicalRecordRead(SQLModel):
    record_id: int
    patient_id: int
    created_by_employee_id: int
    created_date: str
    visit_history: Optional[str] = None
    diagnoses: Optional[str] = None
    examination_results: Optional[str] = None
    prescribed_medications: Optional[str] = None

class ExaminationCreate(SQLModel):
    examination_type: str
    date_time: Optional[str] = None
    patient_id: int
    results: Optional[str] = None
    doctor_id: int

class ExaminationRead(SQLModel):
    examination_id: int
    examination_type: str
    date_time: Optional[str] = None
    patient_id: int
    results: Optional[str] = None
    doctor_id: int

class AppointmentCreate(SQLModel):
    patient_id: int
    doctor_id: int
    registered_by_employee_id: int
    date_time: str
    status: str = "confirmed"

class AppointmentRead(SQLModel):
    appointment_id: int
    patient_id: int
    doctor_id: int
    registered_by_employee_id: int
    date_time: str
    status: str


#Например
#пользователь отправляет: {"full_name": "Иванов Иван"}
#используем PatientCreate для проверки данных
#Сохраняем в базу - база сама назначает patient_id = 1
#Показываем пользователю: {"patient_id": 1, "full_name": "Иванов Иван"} используя PatientRead