
from sqlmodel import Session, select
from typing import List, Optional
from models import *
from database import engine

class DatabaseRequests:
    """Класс для работы с запросами к базе данных поликлиники"""

    def __init__(self):
        self.engine = engine

    def _init_data(self, session: Session):
        """Инициализация тестовых данных"""
        print("Инициализация тестовых данных для поликлиники...")

        #создаем
        registry = Registry(
            department_name="Основная регистратура",
            work_schedule="Пн-Пт 8:00-20:00",
            phone="+7-999-123-45-67"
        )
        session.add(registry)
        session.commit()
        session.refresh(registry)

        
        employee = RegistryEmployee(
            full_name="Иванова Мария Петровна",
            position="Сотрудник регистратуры",
            registry_id=registry.registry_id,
            contact_info="+7-999-765-43-21"
        )
        session.add(employee)
        session.commit()
        session.refresh(employee)

        
        patient = Patient(
            full_name="Петров Алексей Сергеевич",
            birth_date="1990-05-15",
            insurance_policy_number="123456789012345",
            phone="+7-999-111-22-33"
        )
        session.add(patient)
        session.commit()

        
        doctor = Doctor(
            full_name="Сидорова Анна Владимировна",
            specialization="Терапевт",
            work_schedule="Пн-Ср-Пт 9:00-18:00",
            contact_info="+7-999-222-33-44"
        )
        session.add(doctor)
        session.commit()

        print("Тестовые данные добавлены!")

    #пациенты
    def get_all_patients(self) -> List[Patient]:
        """Получить всех пациентов"""
        with Session(self.engine) as session:
            return session.exec(select(Patient)).all()

    def get_patient_by_id(self, patient_id: int) -> Optional[Patient]:
        """Получить пациента по ID"""
        with Session(self.engine) as session:
            return session.get(Patient, patient_id)

    def create_patient(self, patient_data: dict) -> Patient:
        """Создать нового пациента"""
        with Session(self.engine) as session:
            patient = Patient(**patient_data)
            session.add(patient)
            session.commit()
            session.refresh(patient)
            return patient

    def update_patient(self, patient_id: int, patient_data: dict) -> Optional[Patient]:
        """Обновить данные пациента"""
        with Session(self.engine) as session:
            patient = session.get(Patient, patient_id)
            if patient:
                for key, value in patient_data.items():
                    if hasattr(patient, key):
                        setattr(patient, key, value)
                session.add(patient)
                session.commit()
                session.refresh(patient)
                return patient
            return None

    def delete_patient(self, patient_id: int) -> bool:
        """Удалить пациента"""
        with Session(self.engine) as session:
            patient = session.get(Patient, patient_id)
            if patient:
                session.delete(patient)
                session.commit()
                return True
            return False

    #врачи
    def get_all_doctors(self) -> List[Doctor]:
        """Получить всех врачей"""
        with Session(self.engine) as session:
            return session.exec(select(Doctor)).all()

    def get_doctor_by_id(self, doctor_id: int) -> Optional[Doctor]:
        """Получить врача по ID"""
        with Session(self.engine) as session:
            return session.get(Doctor, doctor_id)

    def get_doctors_by_specialization(self, specialization: str) -> List[Doctor]:
        """Получить врачей по специализации"""
        with Session(self.engine) as session:
            return session.exec(select(Doctor).where(Doctor.specialization == specialization)).all()

    def create_doctor(self, doctor_data: dict) -> Doctor:
        """Создать нового врача"""
        with Session(self.engine) as session:
            doctor = Doctor(**doctor_data)
            session.add(doctor)
            session.commit()
            session.refresh(doctor)
            return doctor

    #запись на приём
    def get_all_appointments(self) -> List[Appointment]:
        """Получить все записи на прием"""
        with Session(self.engine) as session:
            return session.exec(select(Appointment)).all()

    def get_appointments_by_patient(self, patient_id: int) -> List[Appointment]:
        """Получить записи пациента"""
        with Session(self.engine) as session:
            return session.exec(select(Appointment).where(Appointment.patient_id == patient_id)).all()

    def get_appointments_by_doctor(self, doctor_id: int) -> List[Appointment]:
        """Получить записи врача"""
        with Session(self.engine) as session:
            return session.exec(select(Appointment).where(Appointment.doctor_id == doctor_id)).all()

    def create_appointment(self, appointment_data: dict) -> Appointment:
        """Создать новую запись на прием"""
        with Session(self.engine) as session:
            appointment = Appointment(**appointment_data)
            session.add(appointment)
            session.commit()
            session.refresh(appointment)
            return appointment

    def update_appointment_status(self, appointment_id: int, status: str) -> Optional[Appointment]:
        """Обновить статус записи"""
        with Session(self.engine) as session:
            appointment = session.get(Appointment, appointment_id)
            if appointment:
                appointment.status = status
                session.add(appointment)
                session.commit()
                session.refresh(appointment)
                return appointment
            return None

    #обследования
    def get_all_examinations(self) -> List[Examination]:
        """Получить все обследования"""
        with Session(self.engine) as session:
            return session.exec(select(Examination)).all()

    def create_examination(self, examination_data: dict) -> Examination:
        """Создать новое обследование"""
        with Session(self.engine) as session:
            examination = Examination(**examination_data)
            session.add(examination)
            session.commit()
            session.refresh(examination)
            return examination

    #медкарта
    def get_all_medical_records(self) -> List[MedicalRecord]:
        """Получить все медицинские карты"""
        with Session(self.engine) as session:
            return session.exec(select(MedicalRecord)).all()

    def get_medical_record_by_patient(self, patient_id: int) -> Optional[MedicalRecord]:
        """Получить медкарту пациента"""
        with Session(self.engine) as session:
            return session.exec(select(MedicalRecord).where(MedicalRecord.patient_id == patient_id)).first()

    def create_medical_record(self, medical_record_data: dict) -> MedicalRecord:
        """Создать новую медицинскую карту"""
        with Session(self.engine) as session:
            medical_record = MedicalRecord(**medical_record_data)
            session.add(medical_record)
            session.commit()
            session.refresh(medical_record)
            return medical_record