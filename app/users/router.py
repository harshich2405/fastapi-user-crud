from fastapi import APIRouter, Depends, HTTPException, status
from app.users.schemas import UserCreate, UserResponse, UserUpdate
from app.users.view import create_user, delete_user, get_all_users, get_user_by_id, update_user, get_user_tasks
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.tasks.schemas import TaskResponse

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

@router.get("", response_model=list[UserResponse])
# This endpoint retrieves all users from the database. It calls the get_all_users function to fetch the list of users and returns it to the client.
def get_all_users_endpoint(db: Session = Depends(get_db)):
    users = get_all_users(db) # Call the get_all_users function to fetch all users from the database.
    return users

@router.get("/{user_id}", response_model=UserResponse)
# This endpoint retrieves a specific user by their ID. It calls the get_user_by_id function to fetch the user from the database and returns it to the client. If the user is not found, it raises a 404 HTTP exception.
def get_user_by_id_endpoint(user_id: int, db: Session = Depends(get_db)):
    user = get_user_by_id(db, user_id) # Call the get_user_by_id function to fetch the user from the database.
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.get("/{user_id}/tasks", response_model=list[TaskResponse])
def get_user_tasks_endpoint(user_id: int, db: Session = Depends(get_db)):
    tasks = get_user_tasks(db, user_id)
    if tasks is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return tasks

@router.put("/{user_id}", response_model=UserResponse)
# This endpoint updates an existing user's information. It receives the user ID and the updated data from the client, validates it, and then calls the update_user function to modify the user's information in the database. If the user is not found, it raises a 404 HTTP exception.
def update_user_endpoint(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    try:
        updated_user = update_user(db, user_id, user_data)
        # If the user is not found, raise a 404 HTTP exception.
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return updated_user
    except IntegrityError:
        db.rollback()
        # If the email already exists, raise a 409 HTTP exception.
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists"
        )

@router.delete("/{user_id}")
# This endpoint deletes a specific user by their ID. It calls the delete_user function to remove the user from the database and returns the deleted user's information to the client. If the user is not found, it raises a 404 HTTP exception.
def delete_user_endpoint(user_id: int, db: Session = Depends(get_db)):
    deleted_user = delete_user(db, user_id) # Call the delete_user function to remove the user from the database.
    if deleted_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found")
    return {"message": "User deleted successfully"}