from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Address(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(nullable=False, max_length=200)
    street: Optional[str] = Field(default=None, max_length=300)
    city: Optional[str] = Field(default=None, max_length=200)
    latitude: float = Field(nullable=False, index=True)
    longitude: float = Field(nullable=False, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

