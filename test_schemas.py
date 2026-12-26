
from app.schemas import SaleCreate, SaleOut, PredictionInput
from pydantic import ValidationError


# 1. Valid sales data
sale_data = {
    "product_name": "Oversized T-Shirt",
    "category": "Fashion",
    "price": 899,
    "discount_percent": 20,
    "rating": 4.5,
    "stock": 100,
    "units_sold": 65
}

sale = SaleCreate(**sale_data)

print("Valid sale:")
print(sale.model_dump())


# 2. Invalid sales data
invalid_data = sale_data.copy()
invalid_data["price"] = -100

try:
    SaleCreate(**invalid_data)

except ValidationError as error:
    print("\nValidation error:")
    print(error)


# 3. Prediction input
prediction_data = {
    "category": "Fashion",
    "price": 1500,
    "discount_percent": 15,
    "rating": 4.2,
    "stock": 100
}

prediction = PredictionInput(**prediction_data)

print("\nValid prediction input:")
print(prediction.model_dump())


print("\nPydantic testing completed!")
