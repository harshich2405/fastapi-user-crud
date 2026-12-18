from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routers import users

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
# Include the users router to handle user-related endpoints
app.include_router(users.router)

@app.get("/")
def home():
    return {"message" : "Welcome to User CRUD API application!"}