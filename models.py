from sqlalchemy import Column, Integer, VARCHAR
from database import Base

class RegistroMarca(Base):
    __tablename__="RegistroMarca"
    id = Column(Integer, primary_key=True, index=True)
    marca = Column(VARCHAR, index=True)
    titular = Column(VARCHAR, index=True)
