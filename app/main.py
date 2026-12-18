from fastapi import FastAPI
from app.database import engine, Base
from app.users import models
from app.users import views

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
# Include the users router to handle user-related endpoints
app.include_router(views.router)

@app.get("/")
def home():
    return {"message" : "Welcome to User CRUD API application!"}