from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "sqlite:///./users.db"

engine = create_engine(
    DATABASE_URL, 
    echo=True)

SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False, 
    bind=engine)

class Base(DeclarativeBase):
    pass

# Dependency to get the database session
def get_db():
    db = SessionLocal() # Create a new database session

    try:
        yield db # Provides the Session to the FastAPI endpoint.

    finally:
        db.close()