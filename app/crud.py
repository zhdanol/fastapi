from sqlalchemy.orm import Session
from sqlalchemy import and_
import app.models as models, app.schemas as schemas

def create_advert(db: Session, advert: schemas.AdvertCreate):
    db_advert = models.Advert(**advert.model_dump())
    db.add(db_advert)
    db.commit()
    db.refresh(db_advert)
    return db_advert

def get_advert(db: Session, advert_id: int):
    return db.query(models.Advert).filter(models.Advert.id == advert_id).first()

def update_advert(db: Session, advert_id: int, advert_update:schemas.AdvertUpdate):
    db_advert = db.query(models.Advert).filter(models.Advert.id == advert_id).first()
    if db_advert:
        update_data = advert_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_advert, field, value)
        db.commit()
        db.refresh(db_advert)
        return db_advert
    
def delete_advert(db: Session, advert_id: int):
    db_advert = db.query(models.Advert).filter(models.Advert.id == advert_id).first()
    if db_advert:
        db.delete(db_advert)
        db.commit()
        return True
    return False

def search_advert(db: Session, title: str = None, description: str = None, price_min: float = None, price_max: float = None, author: str = None):
    query = db.query(models.Advert)
    
    filters = []
    if title:
        filters.append(models.Advert.title.ilike(f"%{title}%"))
    if description:
        filters.append(models.Advert.description.ilike(f"%{description}%"))
    if author:
        filters.append(models.Advert.author.ilike(f"%{author}%"))
    if price_min is not None:
        filters.append(models.Advert.price >= price_min)
    if price_max is not None:
        filters.append(models.Advert.price <= price_max)
        
    if filters:
        query = query.filter(and_(*filters))
        
    return query.all()
