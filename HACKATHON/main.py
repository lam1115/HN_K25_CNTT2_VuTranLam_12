from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schema import NewPatient, ApiListResponse, ApiResponse
from service import (
    get_all_appointments,
    get_appointment_by_status,
    get_appointment_by_id,
    new_appointment,
    update_appointment_by_id,
    deleta_appointment_by_id,
)

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "API đang chạy", "data": None}


@app.get(
    "/appointments", response_model=ApiListResponse, status_code=status.HTTP_200_OK
)
def get_all(db: Session = Depends(get_db)):
    result = get_all_appointments(db)

    if not result:
        return {
            "statusCode": 200,
            "error": None,
            "message": "Danh sách lịch hẹn đang trống",
            "data": result,
        }

    return {
        "statusCode": 200,
        "error": None,
        "message": "Lấy danh sách lịch hẹn thành công",
        "data": result,
    }


@app.get(
    "/appointments/search",
    response_model=ApiListResponse,
    status_code=status.HTTP_200_OK,
)
def get_appointments_status(status_appointment: str, db: Session = Depends(get_db)):
    result = get_appointment_by_status(status_appointment, db)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy lịch hẹn theo trạng thái",
                "error": "Not found",
            },
        )

    return {
        "statusCode": 200,
        "error": None,
        "message": "Danh sách lịch hẹn theo trạng thái",
        "data": result,
    }


@app.get(
    "/appointments/{appointment_id}",
    response_model=ApiResponse,
    status_code=status.HTTP_200_OK,
)
def get_appointment_id(appointment_id: int, db: Session = Depends(get_db)):
    result = get_appointment_by_id(appointment_id, db)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy lịch hẹn",
                "error": "Not found",
            },
        )

    return {
        "statusCode": 200,
        "error": None,
        "message": "Chi tiết lịch hẹn",
        "data": result,
    }


@app.post(
    "/appointments", response_model=ApiResponse, status_code=status.HTTP_201_CREATED
)
def create_appointment(patient: NewPatient, db: Session = Depends(get_db)):
    result = new_appointment(patient, db)

    if result == 1:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"message": "Thông tin lịch hẹn đã trùng", "error": "Conflict"},
        )

    return {
        "statusCode": 201,
        "error": None,
        "message": "Thêm lịch hẹn thành công",
        "data": result,
    }


@app.put("/appointments", response_model=ApiResponse, status_code=status.HTTP_200_OK)
def update_appointment(
    appointment_id: int, appointment: NewPatient, db: Session = Depends(get_db)
):
    result = update_appointment_by_id(appointment_id, appointment, db)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy lịch hẹn dể cập nhật",
                "error": "Not found",
            },
        )

    return {
        "statusCode": 200,
        "error": None,
        "message": "Cập nhật thành công",
        "data": result,
    }


@app.delete("/appointments", response_model=ApiResponse, status_code=status.HTTP_200_OK)
def delele_appointment(appointment_id: int, db: Session = Depends(get_db)):
    result = deleta_appointment_by_id(appointment_id, db)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy lịch hẹn dể xóa",
                "error": "Not found",
            },
        )

    return {
        "statusCode": 200,
        "error": None,
        "message": "Xóa lịch hẹn thành công",
        "data": None,
    }
