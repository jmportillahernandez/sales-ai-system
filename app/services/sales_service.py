from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import SalesRecord
from app.utils.friedman_metrics import calculate_avg_ticket, calculate_items_per_ticket


def create_sales_record(db: Session, payload):
    avg_ticket = calculate_avg_ticket(payload.revenue, payload.tickets)
    items_per_ticket = calculate_items_per_ticket(payload.units, payload.tickets)

    record = SalesRecord(
        seller_name=payload.seller_name,
        branch_name=payload.branch_name,
        sale_date=payload.sale_date,
        tickets=payload.tickets,
        units=payload.units,
        revenue=payload.revenue,
        conversion_rate=payload.conversion_rate,
        avg_ticket=avg_ticket,
        items_per_ticket=items_per_ticket,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_sales_records(db: Session, seller_name: str | None = None, branch_name: str | None = None):
    query = db.query(SalesRecord)

    if seller_name:
        query = query.filter(SalesRecord.seller_name == seller_name)

    if branch_name:
        query = query.filter(SalesRecord.branch_name == branch_name)

    return query.order_by(SalesRecord.sale_date.desc()).all()


def get_sales_summary(db: Session, seller_name: str | None = None, branch_name: str | None = None):
    query = db.query(
        func.sum(SalesRecord.revenue).label("total_revenue"),
        func.sum(SalesRecord.tickets).label("total_tickets"),
        func.sum(SalesRecord.units).label("total_units"),
        func.avg(SalesRecord.conversion_rate).label("avg_conversion_rate"),
        func.avg(SalesRecord.avg_ticket).label("avg_ticket"),
        func.avg(SalesRecord.items_per_ticket).label("avg_items_per_ticket"),
    )

    if seller_name:
        query = query.filter(SalesRecord.seller_name == seller_name)

    if branch_name:
        query = query.filter(SalesRecord.branch_name == branch_name)

    result = query.first()

    return {
        "total_revenue": float(result.total_revenue or 0),
        "total_tickets": int(result.total_tickets or 0),
        "total_units": int(result.total_units or 0),
        "avg_conversion_rate": round(float(result.avg_conversion_rate or 0), 2),
        "avg_ticket": round(float(result.avg_ticket or 0), 2),
        "avg_items_per_ticket": round(float(result.avg_items_per_ticket or 0), 2),
    }