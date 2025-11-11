from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select
from typing import List
from .. import schemas, crud, utils
from ..deps import get_session
from ..models import Address
from ..logging_config import logger

router = APIRouter(prefix="/addresses", tags=["addresses"])

@router.post("/", response_model=schemas.AddressRead, status_code=status.HTTP_201_CREATED)
def create_address(payload: schemas.AddressCreate, session: Session = Depends(get_session)):
    logger.info("Create address requested: %s", payload.name)
    return crud.create_address(session, payload.dict())

@router.get("/{address_id:int}", response_model=schemas.AddressRead)
def read_address(address_id: int, session: Session = Depends(get_session)):
    addr = crud.get_address(session, address_id)
    if not addr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")
    return addr

@router.patch("/{address_id:int}", response_model=schemas.AddressRead)
def patch_address(address_id: int, payload: schemas.AddressUpdate, session: Session = Depends(get_session)):
    addr = crud.get_address(session, address_id)
    if not addr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")
    updates = payload.dict(exclude_unset=True)
    return crud.update_address(session, addr, updates)

@router.delete("/{address_id:int}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(address_id: int, session: Session = Depends(get_session)):
    addr = crud.get_address(session, address_id)
    if not addr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Address not found")
    crud.delete_address(session, addr)
    return {}

@router.get("/", response_model=List[schemas.AddressRead])
def list_addresses(limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), session: Session = Depends(get_session)):
    return crud.list_addresses(session, limit=limit, offset=offset)

@router.get("/within", response_model=List[schemas.AddressRead])
def addresses_within(
    latitude: float,
    longitude: float,
    distance_km: float = Query(5.0, gt=0.0),
    limit: int = Query(100, ge=1, le=1000),
    session: Session = Depends(get_session),
):
    # bounding box prefilter
    import math
    lat_deg = distance_km / 111.32
    lon_deg = abs(distance_km / (111.32 * math.cos(math.radians(latitude)))) if math.cos(math.radians(latitude)) != 0 else 180

    min_lat = latitude - lat_deg
    max_lat = latitude + lat_deg
    min_lon = longitude - lon_deg
    max_lon = longitude + lon_deg

    stmt = select(Address).where(
        Address.latitude >= min_lat,
        Address.latitude <= max_lat,
        Address.longitude >= min_lon,
        Address.longitude <= max_lon,
    ).limit(2000)

    candidates = session.exec(stmt).all()

    results = []
    for a in candidates:
        d = utils.haversine_km(latitude, longitude, a.latitude, a.longitude)
        if d <= distance_km:
            results.append((d, a))

    results.sort(key=lambda x: x[0])
    final = [addr for _, addr in results][:limit]
    logger.info("Found %d addresses within %.3f km of (%.6f, %.6f)", len(final), distance_km, latitude, longitude)
    return final

