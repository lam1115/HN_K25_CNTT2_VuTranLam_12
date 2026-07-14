from pydantic import BaseModel, ConfigDict


class NewPatient(BaseModel):
    patient_name: str
    doctor_name: str
    appointment_date: str
    status: str


class PatientResponse(BaseModel):
    id: int
    patient_name: str
    doctor_name: str
    appointment_date: str
    status: str

    model_config = ConfigDict(from_attributes=True)


class ApiResponse(BaseModel):
    statusCode: int
    error: str | None = None
    message: str
    data: PatientResponse | None = None


class ApiListResponse(BaseModel):
    statusCode: int
    error: str | None = None
    message: str
    data: list[PatientResponse] | None = None
