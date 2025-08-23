from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, database, schemas

from database import engine, SessionLo
from fastapi.middleware.cors import CORSMiddleware


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:3000",
    "https://frontend-signal-ptest.vercel.app/",
    "https://frontend-signal-ptest-git-main-luigi-code677s-projects.vercel.app/",
    "https://frontend-signal-ptest-15v55yijy-luigi-code677s-projects.vercel.app/",
    "https://frontend-signal-ptest-luigi-code677s-projects.vercel.app/"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = database.SessionLo()
    try:
        yield db
    finally:
        db.close()

@app.post("/marcas/", response_model=schemas.MarcaResponse)
def crearMarca(marca: schemas.MarcaCreate, db: Session = Depends(get_db)):
    db_marca = models.RegistroMarca(**marca.model_dump())
    db.add(db_marca)
    db.commit()
    db.refresh(db_marca)
    return db_marca

@app.get("/marcas/", response_model=list[schemas.MarcaResponse])
def traerMarcas(db: Session = Depends(get_db)):
    return db.query(models.RegistroMarca).all()

@app.get("/marcas/{marca_id}", response_model=schemas.MarcaResponse)
def traerMarcaId(marca_id:int, db: Session = Depends(get_db)):
    db_marca = db.query(models.RegistroMarca).filter(models.RegistroMarca.id == marca_id).first()
    if db_marca is None:
        raise HTTPException(status_code=404, detail="Esta marca no existe")
    return db_marca

@app.put("/marcas/{marca_id}", response_model=schemas.MarcaResponse)
def editarMarcaId(marca_id:int, marca: schemas.MarcaCreate, db: Session = Depends(get_db)):
    db_marca = db.query(models.RegistroMarca).filter(models.RegistroMarca.id == marca_id).first()
    if db_marca is None:
        raise HTTPException(status_code=404, detail="Esta marca no existe")
    db_marca.marca = marca.marca
    db_marca.titular = marca.titular
    db.commit()
    db.refresh(db_marca)
    return db_marca

@app.delete("/marcas/{marca_id}", response_model=schemas.MarcaResponse)
def borrarMarca(marca_id: int, db: Session = Depends(get_db)):
    db_marca = db.query(models.RegistroMarca).filter(models.RegistroMarca.id == marca_id).first()
    if db_marca is None:
        raise HTTPException(status_code=404, detail="Esta marca no existe")
    
    db.delete(db_marca)
    db.commit()
    return db_marca 