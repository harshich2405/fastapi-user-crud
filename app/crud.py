from sqlalchemy.orm import Session
from app.models import User
from app.schemas import UserCreate

# This function creates a new user in the database using the provided SQLAlchemy session and user data.
def create_user(db: Session, user: UserCreate):
    new_user = User(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user