from pydantic import BaseModel

class ProductCreate(BaseModel):
    name:str
    descripton:str
    price:float
    stock:int
    category:str

class ProductResponse(ProductCreate):
    id:int
    class Config:
        from_attributes = True
        
