from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from typing import List
from mysite.database.db import SessionLocal
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryInputSchema, SubCategoryOutSchema


sub_category_router = APIRouter(prefix='/sub_category', tags=['SubCategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@sub_category_router.post('/', response_model=SubCategoryOutSchema)
async def create_sub_category(sub_category: SubCategoryInputSchema, db: Session = Depends(get_db)):
    sub_category_db = SubCategory(**sub_category.dict())
    db.add(sub_category_db)
    db.commit()
    db.refresh(sub_category_db)
    return sub_category_db


@sub_category_router.get('/', response_model=List[SubCategoryOutSchema])
async def list_sub_category(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()


@sub_category_router.get('/{sub_category_id}', response_model=SubCategoryOutSchema)
async def detail_sub_category(sub_category_id: int, db: Session = Depends(get_db)):
    sub_category = db.query(SubCategory).filter(SubCategory.id == sub_category_id).first()
    if not sub_category:
        raise HTTPException(detail='Мындай sub_category жок', status_code=400)
    return sub_category


@sub_category_router.put('/{sub_category_id}', response_model=dict)
async def update_sub_category(sub_category_id: int, sub_category: SubCategoryInputSchema,
                              db: Session = Depends(get_db)):
    sub_category_db = db.query(SubCategory).filter(SubCategory.id == sub_category_id).first()
    if not sub_category_db:
        raise HTTPException(detail='Мындай sub_category жок', status_code=400)

    for sub_category_key, sub_category_value in sub_category.dict().items():
        setattr(sub_category_db, sub_category_key, sub_category_value)

    db.commit()
    db.refresh(sub_category_db)
    return {'message': "SubCategory озгорулду"}


@sub_category_router.delete('/{sub_category_id}', response_model=dict)
async def delete_sub_category(sub_category_id: int, db: Session = Depends(get_db)):
    sub_category = db.query(SubCategory).filter(SubCategory.id == sub_category_id).first()
    if not sub_category:
        raise HTTPException(detail='Мындай sub_category жок', status_code=400)
    db.delete(sub_category)
    db.commit()
    return {'message': 'SubCategory удалит болду'}
