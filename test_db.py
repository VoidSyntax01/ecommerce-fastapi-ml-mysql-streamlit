from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine

try:
    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT DATABASE()")
        )

        database_name = result.scalar()

        print("Database connection successful!")
        print("Connected database:", database_name)

except SQLAlchemyError as error:
    print("Database connection failed!")
    print("Error:", error)
