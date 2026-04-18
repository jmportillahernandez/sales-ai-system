from sqlalchemy import Column, Integer, String, Float, Date
from app.database import Base


class SalesRecord(Base):
    __tablename__ = "sales_records"

    id = Column(Integer, primary_key=True, index=True)
    seller_name = Column(String(150), nullable=False)
    branch_name = Column(String(150), nullable=False)
    sale_date = Column(Date, nullable=False)
    tickets = Column(Integer, nullable=False, default=0)
    units = Column(Integer, nullable=False, default=0)
    revenue = Column(Float, nullable=False, default=0.0)
    conversion_rate = Column(Float, nullable=True)
    avg_ticket = Column(Float, nullable=True)
    items_per_ticket = Column(Float, nullable=True)