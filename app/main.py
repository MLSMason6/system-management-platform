from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from .database import Base, SessionLocal, engine
from .models import System
from .schemas import SystemCreate, SystemResponse


Base.metadata.create_all(bind=engine)

app = FastAPI(title="System Management Platform")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "System Management Platform is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/systems", response_model=list[SystemResponse])
def get_systems(db: Session = Depends(get_db)):
    return db.query(System).all()


@app.get("/systems/{system_id}", response_model=SystemResponse)
def get_system(system_id: int, db: Session = Depends(get_db)):
    system = db.get(System, system_id)

    if system is None:
        raise HTTPException(status_code=404, detail="System not found")

    return system


@app.post("/systems", response_model=SystemResponse, status_code=201)
def create_system(system_data: SystemCreate, db: Session = Depends(get_db)):
    system = System(**system_data.model_dump())

    db.add(system)
    db.commit()
    db.refresh(system)

    return system


@app.put("/systems/{system_id}", response_model=SystemResponse)
def update_system(
    system_id: int,
    system_data: SystemCreate,
    db: Session = Depends(get_db),
):
    system = db.get(System, system_id)

    if system is None:
        raise HTTPException(status_code=404, detail="System not found")

    for field, value in system_data.model_dump().items():
        setattr(system, field, value)

    db.commit()
    db.refresh(system)

    return system


@app.delete("/systems/{system_id}")
def delete_system(system_id: int, db: Session = Depends(get_db)):
    system = db.get(System, system_id)

    if system is None:
        raise HTTPException(status_code=404, detail="System not found")

    db.delete(system)
    db.commit()

    return {"message": "System deleted successfully"}