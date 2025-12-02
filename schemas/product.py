from pydantic import BaseModel

class Product(BaseModel):
    id: int | None = None
    name: str
    price: float
    quantity: int
    description: str

    class Config:
        orm_mode = True