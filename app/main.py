from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
import app.models as models, app.crud as crud, app.schemas as schemas, app.database as database
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advert service", version="1.0.0")

@app.post("/advertisement", response_model=schemas.Advertisement)
def create_advert(advertisement: schemas.AdvertCreate, db: Session = Depends(get_db)):
    return crud.create_advert(db=db, advert=advertisement)

@app.get("/advertisement/{advert_id}", response_model=schemas.Advertisement)
def read_advert(advert_id: int, db: Session = Depends(get_db)):
    db_advert = crud.get_advert(db, advert_id=advert_id)
    if db_advert is None:
        raise HTTPException(status_code=404, detail="Advertsisement not found")
    return db_advert

@app.patch("/advertisement/{advert_id}", response_model=schemas.Advertisement)
def update_advert(advert_id: int, advertisement: schemas.AdvertUpdate, db: Session = Depends(get_db)):
    db_advert = crud.update_advert(db, advert_id=advert_id, advert_update= advertisement)
    if db_advert is None:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return db_advert

@app.delete("/advertisement/{advert_id}")
def delete_advert(advert_id: int, db: Session = Depends(get_db)):
    success = crud.delete_advert(db, advert_id=advert_id)
    if not success:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return {"message":"Advert deleted successfully"}

@app.get("/advertisement", response_model=list[schemas.Advertisement])
def search_advert(
    title: Optional[str] = Query(None, description="Search in title"),
    description: Optional[str] = Query(None, description="Search in description"),
    author: Optional[str] = Query(None, description="Search in author"),
    price_min: Optional[float] = Query(None, description="Search in price_min"),
    price_max: Optional[float] = Query(None, description="Search in price_max"),
    db: Session = Depends(get_db)
):
    return crud.search_advert(
        db=db,
        title=title,
        description=description,
        author=author,
        price_min=price_min,
        price_max=price_max
    )

@app.get("/")
def read_root():
    return {"message": "Advert service is running"}