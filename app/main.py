from fastapi import FastAPI
from app.database import engine, Base
from app.users import models
from app.tasks import models as task_models
from app.users.router import router as users_router
from app.tasks.router import router as tasks_router

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
# Include the users router to handle user-related endpoints
app.include_router(users_router)
app.include_router(tasks_router)

@app.get("/")
def home():
    return {"message" : "Welcome to User CRUD API application!"}