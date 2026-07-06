# models.py
from sqlalchemy import Column, Integer, String
from pydantic import BaseModel
from database import Base

class ShipmentModel(Base):
    __tablename__ = "shipments"
    
    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(50), unique=True, nullable=False, index=True)
    status = Column(String(50), default="PREPARING")

class ShipmentCreate(BaseModel):
    tracking_number: str

class ShipmentResponse(BaseModel):
    id: int
    tracking_number: str
    status: str

    class Config:
        orm_mode = True