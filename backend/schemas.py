from pydantic import BaseModel

class ClinicBase(BaseModel):
    clinic_name: str
    doctor_name: str
    clinic_address: str
    phone_number: str
    services: str

class ClinicCreate(ClinicBase):
    pass

class ClinicResponse(ClinicBase):
    id: int

    class Config:
        from_attributes = True
