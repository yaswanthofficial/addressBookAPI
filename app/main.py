from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas, crud
from .config import settings, logger
from typing import List

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    description=settings.API_DESCRIPTION
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/addresses/", response_model=schemas.AddressResponse, status_code=201)
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_address(db, address)
    except Exception as e:
        logger.error(f"API Error creating address: {str(e)}")
        raise HTTPException(status_code=400, detail="Failed to create address")

@app.get("/addresses/", response_model=List[schemas.AddressResponse])
def get_addresses(db: Session = Depends(get_db)):
    try:
        return crud.get_addresses(db)
    except Exception as e:
        logger.error(f"API Error retrieving addresses: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to retrieve addresses")

@app.put("/addresses/{address_id}", response_model=schemas.AddressResponse)
def update_address(address_id: int, address: schemas.AddressUpdate, db: Session = Depends(get_db)):
    try:
        db_address = crud.update_address(db, address_id, address)
        if not db_address:
            raise HTTPException(status_code=404, detail="Address not found")
        return db_address
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"API Error updating address {address_id}: {str(e)}")
        raise HTTPException(status_code=400, detail="Failed to update address")

@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    try:
        result = crud.delete_address(db, address_id)
        if not result:
            raise HTTPException(status_code=404, detail="Address not found")
        return {"message": "Address deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"API Error deleting address {address_id}: {str(e)}")
        raise HTTPException(status_code=400, detail="Failed to delete address")

@app.get("/addresses/nearby/", response_model=schemas.NearbyAddressesResponse)
def get_nearby(
    lat: float = Query(..., ge=settings.MIN_LATITUDE, le=settings.MAX_LATITUDE, description="Latitude of search center"),
    lon: float = Query(..., ge=settings.MIN_LONGITUDE, le=settings.MAX_LONGITUDE, description="Longitude of search center"),
    distance: float = Query(..., gt=0, le=settings.MAX_DISTANCE_KM, description="Search radius in kilometers"),
    db: Session = Depends(get_db)
):
    try:
        addresses = crud.get_nearby_addresses(db, lat, lon, distance)
        return schemas.NearbyAddressesResponse(
            addresses=addresses,
            total_count=len(addresses),
            search_center={"latitude": lat, "longitude": lon},
            search_distance_km=distance
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"API Error finding nearby addresses: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to find nearby addresses")
