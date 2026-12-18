from fastapi import FastAPI
from app.database import engine, Base
from app import models

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Welcome to User CRUD API application!"}