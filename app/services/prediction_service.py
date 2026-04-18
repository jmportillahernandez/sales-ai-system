import numpy as np
from sklearn.linear_model import LinearRegression
from sqlalchemy.orm import Session
from app.models import SalesRecord


def predict_next_revenue(db: Session, seller_name: str | None = None, branch_name: str | None = None):
    query = db.query(SalesRecord).order_by(SalesRecord.sale_date.asc())

    if seller_name:
        query = query.filter(SalesRecord.seller_name == seller_name)

    if branch_name:
        query = query.filter(SalesRecord.branch_name == branch_name)

    rows = query.all()

    if len(rows) < 3:
        return {
            "next_period_prediction": 0.0,
            "model_score": 0.0,
            "observations": [
                "Not enough historical data to build a reliable prediction."
            ],
        }

    y = np.array([row.revenue for row in rows], dtype=float)
    X = np.arange(len(y)).reshape(-1, 1)

    model = LinearRegression()
    model.fit(X, y)

    score = model.score(X, y)
    next_x = np.array([[len(y)]])
    prediction = model.predict(next_x)[0]

    observations = []
    if score > 0.7:
        observations.append("Historical trend is relatively stable.")
    else:
        observations.append("Historical trend shows volatility; prediction should be interpreted cautiously.")

    return {
        "next_period_prediction": round(float(prediction), 2),
        "model_score": round(float(score), 4),
        "observations": observations,
    }