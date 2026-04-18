from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import SalesRecordCreate, SalesRecordResponse
from app.services.sales_service import create_sales_record, get_sales_records, get_sales_summary

router = APIRouter(prefix="/sales", tags=["Sales"])


@router.post("/", response_model=SalesRecordResponse)
def store_sales_record(payload: SalesRecordCreate, db: Session = Depends(get_db)):
    return create_sales_record(db, payload)


@router.get("/", response_model=list[SalesRecordResponse])
def list_sales_records(
    seller_name: str | None = Query(default=None),
    branch_name: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_sales_records(db, seller_name=seller_name, branch_name=branch_name)


@router.get("/summary")
def sales_summary(
    seller_name: str | None = Query(default=None),
    branch_name: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return get_sales_summary(db, seller_name=seller_name, branch_name=branch_name)