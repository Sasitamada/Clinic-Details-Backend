from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from crud import get_clinics, create_clinic
from schemas import ClinicCreate, ClinicResponse
from typing import List
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/clinics", response_model=List[ClinicResponse])
def read_clinics(search: str = None, db: Session = Depends(get_db)):
    return get_clinics(db, search)

@app.post("/clinics", response_model=ClinicResponse)
def add_clinic(clinic: ClinicCreate, db: Session = Depends(get_db)):
    return create_clinic(db, clinic)
