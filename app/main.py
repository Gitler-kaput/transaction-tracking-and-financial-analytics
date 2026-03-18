from fastapi import FastAPI
from sqlalchemy import text

import app.models
from app.api.routes.categories import router as categories_router
from app.api.routes.transactions import router as transactions_router
from app.api.routes.users import router as users_router
from app.config import settings
from app.db import Base, engine

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

Base.metadata.create_all(bind=engine)

app.include_router(users_router)
app.include_router(categories_router)
app.include_router(transactions_router)


@app.get("/")
def root():
    return {
        "message": "Transaction Insight API is running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {
            "status": "ok",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "error",
            "database": "disconnected",
            "details": str(e)
        }