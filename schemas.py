from pydantic import BaseModel

class CustomerOut(BaseModel):
    id: int
    name: str
    email: str
    phone: str | None = None
    city: str | None = None

    class Config:
        from_attributes = True