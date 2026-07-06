from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import engine, get_db
from models import Base, ShipmentCreate, ShipmentResponse
from shipment_service import create_new_shipment, get_all_shipments

Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-commerce Shipment API")

@app.post("/shipments", response_model=ShipmentResponse, status_code=status.HTTP_201_CREATED)
def create_shipment(shipment: ShipmentCreate, db: Session = Depends(get_db)):
    return create_new_shipment(db=db, shipment=shipment)

@app.get("/shipments", response_model=List[ShipmentResponse], status_code=status.HTTP_200_OK)
def read_all_shipments(db: Session = Depends(get_db)):
    return get_all_shipments(db=db)