from sqlalchemy import Column, Integer, String
from database import Base

class Clinic(Base):
    __tablename__ = "clinics"

    id = Column(Integer, primary_key=True, index=True)
    clinic_name = Column(String, index=True)
    doctor_name = Column(String)
    clinic_address = Column(String)
    phone_number = Column(String)
    services = Column(String)
