from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas import UserCreate, UserResponse
from app.crud import create_user
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
# This endpoint creates a new user in the database. It receives user data from the client, validates it, and then calls the create_user function to add the user to the database.
def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)): 
    try:
        new_user = create_user(db, user) # Call the create_user function to add the user to the database.
        return new_user
    except IntegrityError:
        db.rollback()  # Rollback the session to avoid leaving it in a broken state
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail="Email already exists")