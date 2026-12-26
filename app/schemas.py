
from pydantic import BaseModel, Field, ConfigDict


# Schema for creating a sales record
class SaleCreate(BaseModel):

    product_name: str = Field(
        min_length=1,
        max_length=120
    )

    category: str = Field(
        min_length=1,
        max_length=80
    )

    price: float = Field(gt=0)

    discount_percent: float = Field(
        ge=0,
        le=100
    )

    rating: float = Field(
        ge=0,
        le=5
    )

    stock: int = Field(ge=0)

    units_sold: int = Field(ge=0)


# Schema for returning sales records
class SaleOut(SaleCreate):

    id: int

    model_config = ConfigDict(from_attributes=True)


# Schema for machine learning prediction input
class PredictionInput(BaseModel):

    category: str

    price: float = Field(gt=0)

    discount_percent: float = Field(
        ge=0,
        le=100
    )

    rating: float = Field(
        ge=0,
        le=5
    )

    stock: int = Field(ge=0)


# Schema for prediction response
class PredictionOutput(BaseModel):

    predicted_units_sold: float
