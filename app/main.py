from pathlib import Path
import joblib
import pandas as pd

from .schemas import PredictionInput, PredictionOutput
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from .database import Base, engine, get_db
from .models import Sale
from .schemas import SaleCreate, SaleOut


# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="E-commerce Sales Analytics & Prediction API",
    description="API for managing e-commerce sales and predicting product sales.",
    version="1.0.0"
)

MODEL_PATH = (
    Path(__file__).resolve().parents[1]
    / "ml"
    / "sales_model.joblib"
)

# 1. Home endpoint
@app.get("/")
def home():
    return {
        "message": "E-commerce ML API is running"
    }


# 2. Create a sales record
@app.post("/sales", response_model=SaleOut)
def create_sale(
    payload: SaleCreate,
    db: Session = Depends(get_db)
):
    try:
        sale = Sale(**payload.model_dump())

        db.add(sale)
        db.commit()
        db.refresh(sale)

        return sale

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to save sales record"
        )


# 3. Retrieve all sales records
@app.get("/sales", response_model=list[SaleOut])
def get_sales(db: Session = Depends(get_db)):

    sales = (
        db.query(Sale)
        .order_by(Sale.id.desc())
        .all()
    )

    return sales


# 4. Sales summary
@app.get("/sales/summary")
def sales_summary(db: Session = Depends(get_db)):

    sales = db.query(Sale).all()

    record_count = len(sales)

    total_units_sold = sum(
        sale.units_sold for sale in sales
    )

    average_price = (
        sum(sale.price for sale in sales) / record_count
        if record_count > 0 else 0
    )

    return {
        "record_count": record_count,
        "total_units_sold": total_units_sold,
        "average_price": round(average_price, 2)
    }

@app.post("/predict", response_model=PredictionOutput)
def predict_sales(payload: PredictionInput):

    # Check whether the trained model exists
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=503,
            detail="Model not trained. Run: python ml/train_model.py"
        )

    # Load the trained model
    model = joblib.load(MODEL_PATH)

    # Convert input into a DataFrame
    frame = pd.DataFrame([payload.model_dump()])

    # Make prediction
    prediction = float(model.predict(frame)[0])

    return {
        "predicted_units_sold": max(0, round(prediction, 2))
    }