from sqlalchemy.orm import Session
from app.users.models import User
from app.users.schemas import UserCreate, UserUpdate
from sqlalchemy import select

# This function creates a new user in the database using the provided SQLAlchemy session and user data.
def create_user(db: Session, user: UserCreate):
    new_user = User(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# This function retrieves all users from the database using the provided SQLAlchemy session.
def get_all_users(db: Session):
    users = db.execute(select(User)).scalars().all()
    return users

def get_user_by_id(db: Session, user_id: int):
    user = db.get(User, user_id)
    return user

def update_user(db: Session, user_id: int, user_data: UserUpdate):
    user = db.get(User, user_id)
    if not user:
        return None 
    user.name = user_data.name
    user.email = user_data.email
    db.commit()
    db.refresh(user)
    return user 

def delete_user(db: Session, user_id: int):
    user = db.get(User, user_id)
    if user is None:
        return None
    db.delete(user)
    db.commit()
    return user