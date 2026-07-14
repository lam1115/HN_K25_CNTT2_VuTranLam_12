from sqlalchemy.orm import Session

from models import AppointmentModel
from schema import NewPatient


def get_all_appointments(db: Session):
    return db.query(AppointmentModel).all()


def get_appointment_by_status(status_appointment: str, db: Session):
    result = db.query(AppointmentModel).filter(
        AppointmentModel.status.ilike(f"%{status_appointment}%")
    )

    if not result:
        return False

    return result


def get_appointment_by_id(appointment_id: int, db: Session):
    result = (
        db.query(AppointmentModel).filter(AppointmentModel.id == appointment_id).first()
    )

    if not result:
        return False

    return result


def new_appointment(patient: NewPatient, db: Session):
    result = (
        db.query(AppointmentModel)
        .filter(
            AppointmentModel.patient_name == patient.patient_name,
            AppointmentModel.doctor_name == patient.doctor_name,
        )
        .first()
    )

    if result:
        return 1

    newPatient = AppointmentModel(
        patient_name=patient.patient_name,
        doctor_name=patient.doctor_name,
        appointment_date=patient.appointment_date,
        status=patient.status,
    )

    db.add(newPatient)
    db.commit()
    db.refresh(newPatient)

    return newPatient


def update_appointment_by_id(appointment_id: int, patient: NewPatient, db: Session):
    result = (
        db.query(AppointmentModel).filter(AppointmentModel.id == appointment_id).first()
    )

    if not result:
        return False

    result.patient_name = patient.patient_name
    result.doctor_name = patient.doctor_name
    result.appointment_date = patient.appointment_date
    result.status = patient.status

    db.commit()
    db.refresh(result)

    return result


def deleta_appointment_by_id(appointment_id: int, db: Session):
    result = (
        db.query(AppointmentModel).filter(AppointmentModel.id == appointment_id).first()
    )

    if not result:
        return False

    try:
        db.delete(result)
        db.commit()

    except Exception as e:
        db.rollback()
        raise e

    return True
