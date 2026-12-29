from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import Base, engine, SessionLocal
from models import EnergyReading

app = FastAPI(title="GridWise API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create database tables
Base.metadata.create_all(bind=engine)


# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Input format for new energy readings
class EnergyInput(BaseModel):
    date: str
    consumption: float


@app.get("/")
def home():
    return {
        "message": "Welcome to GridWise Energy Monitoring System!"
    }


# Add sample readings if database is empty
def add_sample_data():
    db = SessionLocal()

    try:
        if db.query(EnergyReading).count() == 0:

            samples = [
                EnergyReading(date="2026-12-21", consumption=12.5),
                EnergyReading(date="2026-12-22", consumption=14.2),
                EnergyReading(date="2026-12-23", consumption=10.8),
                EnergyReading(date="2026-12-24", consumption=16.3),
                EnergyReading(date="2026-12-25", consumption=13.1)
            ]

            db.add_all(samples)
            db.commit()

    finally:
        db.close()


add_sample_data()


# Get all energy readings
@app.get("/energy")
def get_energy_data(db: Session = Depends(get_db)):

    readings = db.query(EnergyReading).all()

    return {
        "unit": "kWh",
        "readings": [
            {
                "id": reading.id,
                "date": reading.date,
                "consumption": reading.consumption
            }
            for reading in readings
        ]
    }


# Add a new energy reading
@app.post("/energy")
def add_energy_reading(
    data: EnergyInput,
    db: Session = Depends(get_db)
):

    new_reading = EnergyReading(
        date=data.date,
        consumption=data.consumption
    )

    db.add(new_reading)
    db.commit()
    db.refresh(new_reading)

    return {
        "message": "Energy reading added successfully",
        "reading": {
            "id": new_reading.id,
            "date": new_reading.date,
            "consumption": new_reading.consumption
        }
    }


# Calculate energy statistics
@app.get("/energy/summary")
def get_energy_summary(db: Session = Depends(get_db)):

    readings = db.query(EnergyReading).all()

    if not readings:
        return {"message": "No energy readings available"}

    values = [reading.consumption for reading in readings]

    highest = max(readings, key=lambda r: r.consumption)
    lowest = min(readings, key=lambda r: r.consumption)

    total = sum(values)
    average = total / len(values)

    return {
        "total_consumption": round(total, 2),
        "average_consumption": round(average, 2),
        "highest_consumption": {
            "date": highest.date,
            "consumption": highest.consumption
        },
        "lowest_consumption": {
            "date": lowest.date,
            "consumption": lowest.consumption
        },
        "unit": "kWh"
    }