from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db

# Membuat tabel database
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Idol Merchandise API", description="Mini portfolio project for REST APIs")

@app.post("/items/", response_model=schemas.MerchItemResponse, status_code=201)
def create_item(item: schemas.MerchItemCreate, db: Session = Depends(get_db)):
    db_item = models.MerchItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/", response_model=List[schemas.MerchItemResponse])
def read_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    items = db.query(models.MerchItem).offset(skip).limit(limit).all()
    return items

@app.get("/items/{item_id}", response_model=schemas.MerchItemResponse)
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.MerchItem).filter(models.MerchItem.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
