from datetime import date
from pydantic import BaseModel, Field


class SalesRecordCreate(BaseModel):
    seller_name: str = Field(..., min_length=2, max_length=150)
    branch_name: str = Field(..., min_length=2, max_length=150)
    sale_date: date
    tickets: int = Field(..., ge=0)
    units: int = Field(..., ge=0)
    revenue: float = Field(..., ge=0)
    conversion_rate: float | None = Field(default=None, ge=0, le=100)


class SalesRecordResponse(BaseModel):
    id: int
    seller_name: str
    branch_name: str
    sale_date: date
    tickets: int
    units: int
    revenue: float
    conversion_rate: float | None = None
    avg_ticket: float | None = None
    items_per_ticket: float | None = None

    class Config:
        from_attributes = True


class AIAnalysisRequest(BaseModel):
    seller_name: str | None = None
    branch_name: str | None = None
    days: int = Field(default=30, ge=1, le=365)


class PredictionResponse(BaseModel):
    next_period_prediction: float
    model_score: float
    observations: list[str]