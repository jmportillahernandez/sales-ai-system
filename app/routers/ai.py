from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import AIAnalysisRequest, PredictionResponse
from app.services.ai_service import generate_sales_insight
from app.services.prediction_service import predict_next_revenue

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/analysis")
def ai_analysis(payload: AIAnalysisRequest, db: Session = Depends(get_db)):
    return generate_sales_insight(
        db=db,
        seller_name=payload.seller_name,
        branch_name=payload.branch_name,
    )


@router.post("/prediction", response_model=PredictionResponse)
def revenue_prediction(payload: AIAnalysisRequest, db: Session = Depends(get_db)):
    return predict_next_revenue(
        db=db,
        seller_name=payload.seller_name,
        branch_name=payload.branch_name,
    )