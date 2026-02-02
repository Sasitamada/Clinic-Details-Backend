from sqlalchemy.orm import Session
from models import Clinic
from schemas import ClinicCreate

def get_clinics(db: Session, search: str = None):
    query = db.query(Clinic)
    if search:
        query = query.filter(Clinic.clinic_name.ilike(f"%{search}%"))
    return query.all()

def create_clinic(db: Session, clinic: ClinicCreate):
    db_clinic = Clinic(**clinic.model_dump())
    db.add(db_clinic)
    db.commit()
    db.refresh(db_clinic)
    return db_clinic
