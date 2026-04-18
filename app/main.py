from fastapi import FastAPI
from app.config import settings
from app.database import Base, engine
from app.routers.sales import router as sales_router
from app.routers.ai import router as ai_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME)

app.include_router(sales_router)
app.include_router(ai_router)


@app.get("/")
def root():
    return {
        "app": settings.APP_NAME,
        "status": "ok",
        "message": "Sales AI System running successfully"
    }