from sqlalchemy import Column, Integer, Float, String
from database import Base


class EnergyReading(Base):

    __tablename__ = "energy_readings"

    id = Column(Integer, primary_key=True, index=True)

    date = Column(String, nullable=False)

    consumption = Column(Float, nullable=False)