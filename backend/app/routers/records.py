from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas
from ..auth import get_current_user

router = APIRouter(prefix="/records", tags=["records"])

@router.post("", response_model=schemas.RecordOut)
def create_record(payload: schemas.RecordCreate, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    rec = models.Record(user_id=user.id, value=payload.value, memo=payload.memo)
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec

@router.get("", response_model=list[schemas.RecordOut])
def list_records(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return (
        db.query(models.Record)
        .filter(models.Record.user_id == user.id)
        .order_by(models.Record.created_at.desc())
        .limit(200)
        .all()
    )
