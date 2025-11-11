from sqlmodel import select
from sqlmodel import Session
from .models import Address
from typing import List, Optional

def create_address(session: Session, data: dict) -> Address:
    addr = Address(**data)
    session.add(addr)
    session.commit()
    session.refresh(addr)
    return addr

def get_address(session: Session, address_id: int) -> Optional[Address]:
    return session.get(Address, address_id)

def update_address(session: Session, address: Address, updates: dict) -> Address:
    for k, v in updates.items():
        setattr(address, k, v)
    session.add(address)
    session.commit()
    session.refresh(address)
    return address

def delete_address(session: Session, address: Address) -> None:
    session.delete(address)
    session.commit()

def list_addresses(session: Session, limit: int = 100, offset: int = 0) -> List[Address]:
    stmt = select(Address).offset(offset).limit(limit)
    return session.exec(stmt).all()

