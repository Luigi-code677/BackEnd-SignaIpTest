from pydantic import BaseModel

class MarcaBase(BaseModel):
    marca: str
    titular: str

class MarcaCreate(MarcaBase):
    pass

class MarcaResponse(MarcaBase):
    id: int

    class Config:
        from_attributes = True