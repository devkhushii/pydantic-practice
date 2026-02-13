from pydantic import BaseModel, Field , EmailStr #type: ignore
from typing import Optional, List, Dict 
from fastapi import FastAPI, Depends  #type: ignore

app = FastAPI()

class UserSignUp(BaseModel):
    username: str
    email: EmailStr
    password: str
    
    
class Settings(BaseModel):
    app_name: str = "MyApp"
    admin_email: EmailStr
    

def get_settings():
    return Settings()

@app.post("/signup")
def signup(user: UserSignUp):
    return {
        "message": "User signed up successfully",
    }
    
@app.get("/settings")
def get_app_settings(settings: Settings=Depends(get_settings)):
    return settings
    