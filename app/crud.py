from sqlalchemy.orm import Session
from . import models
from math import radians, sin, cos, sqrt, atan2
from .config import settings, logger
from typing import List, Optional

def create_address(db: Session, address):
    try:
        logger.info(f"Creating new address: {address.name}")
        db_address = models.Address(**address.dict())
        db.add(db_address)
        db.commit()
        db.refresh(db_address)
        logger.info(f"Successfully created address with ID: {db_address.id}")
        return db_address
    except Exception as e:
        logger.error(f"Error creating address: {str(e)}")
        db.rollback()
        raise

def get_addresses(db: Session) -> List[models.Address]:
    try:
        logger.info("Retrieving all addresses")
        addresses = db.query(models.Address).all()
        logger.info(f"Retrieved {len(addresses)} addresses")
        return addresses
    except Exception as e:
        logger.error(f"Error retrieving addresses: {str(e)}")
        raise

def update_address(db: Session, address_id: int, address) -> Optional[models.Address]:
    try:
        logger.info(f"Updating address with ID: {address_id}")
        db_address = db.query(models.Address).filter(models.Address.id == address_id).first()
        if not db_address:
            logger.warning(f"Address with ID {address_id} not found")
            return None
        
        db_address.name = address.name
        db_address.latitude = address.latitude
        db_address.longitude = address.longitude
        db.commit()
        db.refresh(db_address)
        logger.info(f"Successfully updated address with ID: {address_id}")
        return db_address
    except Exception as e:
        logger.error(f"Error updating address {address_id}: {str(e)}")
        db.rollback()
        raise

def delete_address(db: Session, address_id: int) -> bool:
    try:
        logger.info(f"Deleting address with ID: {address_id}")
        db_address = db.query(models.Address).filter(models.Address.id == address_id).first()
        if not db_address:
            logger.warning(f"Address with ID {address_id} not found")
            return False
        
        db.delete(db_address)
        db.commit()
        logger.info(f"Successfully deleted address with ID: {address_id}")
        return True
    except Exception as e:
        logger.error(f"Error deleting address {address_id}: {str(e)}")
        db.rollback()
        raise

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

def get_nearby_addresses(db: Session, lat: float, lon: float, distance: float) -> List[models.Address]:
    try:
        logger.info(f"Searching for addresses within {distance}km of ({lat}, {lon})")
        
        if distance > settings.MAX_DISTANCE_KM:
            raise ValueError(f"Distance cannot exceed {settings.MAX_DISTANCE_KM}km")
        
        addresses = db.query(models.Address).all()
        result = []
        for addr in addresses:
            dist = haversine(lat, lon, addr.latitude, addr.longitude)
            if dist <= distance:
                result.append(addr)
        
        logger.info(f"Found {len(result)} addresses within specified distance")
        return result
    except Exception as e:
        logger.error(f"Error finding nearby addresses: {str(e)}")
        raise
