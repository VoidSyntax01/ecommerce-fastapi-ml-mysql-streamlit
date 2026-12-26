
from app.database import engine, Base
from app.models import Sale

print("Model name:", Sale.__name__)
print("Table name:", Sale.__tablename__)

print("\nColumns:")

for column in Sale.__table__.columns:
    print(column.name, "-", column.type)

# Create missing tables if necessary
Base.metadata.create_all(bind=engine)

print("\nDatabase model test successful!")
