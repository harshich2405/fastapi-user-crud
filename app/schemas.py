from pydantic import BaseModel , ConfigDict

# Validates the information received from the client.
class UserCreate(BaseModel):
    name: str
    email: str

# Validates the information sent back to the client. Defines the information returned by the API.
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True) # This allows the Pydantic model to read data from SQLAlchemy models.
    id: int
    name: str
    email: str

# validates the information for updates.
class UserUpdate(BaseModel):
    name: str 
    email: str

