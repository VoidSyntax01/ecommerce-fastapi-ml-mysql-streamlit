# E-commerce Sales Analytics & Prediction

A beginner-friendly end-to-end data science project combining Python, FastAPI, MySQL, Machine Learning and Streamlit.

## Project Overview

This project stores e-commerce sales records in a MySQL database, provides REST API endpoints using FastAPI, trains a Random Forest Regression model to estimate product sales, and displays the results through an interactive Streamlit dashboard.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest Regressor
- FastAPI
- SQLAlchemy
- MySQL
- Streamlit
- Joblib

## Features

- Store and retrieve historical sales records.
- Validate incoming data using Pydantic.
- View sales summaries and category-wise sales.
- Train and evaluate a machine learning model.
- Predict estimated units sold.
- Interactive dashboard for sales analytics and predictions.

## Machine Learning

**Algorithm:** Random Forest Regressor

**Input features:**
- Category
- Price
- Discount percentage
- Rating
- Available stock

**Target:** Units sold

**Evaluation metrics:**
- Mean Absolute Error (MAE)
- R² Score

The included training dataset contains only 20 synthetic examples. Model evaluation results are for demonstration purposes and do not establish real-world predictive accuracy.

## Project Structure

```text
ecommerce_fastapi_ml_mysql_streamlit/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
├── ml/
│   ├── sample_sales.csv
│   ├── train_model.py
│   └── sales_model.joblib
├── streamlit_app/
│   └── dashboard.py
├── schema.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure your MySQL credentials in `.env`.
5. Ensure the database and sales table exist.

## Run the Machine Learning Model

```bash
python ml/train_model.py
```

## Run FastAPI

```bash
python -m uvicorn app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Run Streamlit

Open another terminal and execute:

```bash
python -m streamlit run streamlit_app/dashboard.py
```

## Important

The sample dataset is synthetic and intended for learning. Real-world use requires more representative historical sales data and proper model validation.
