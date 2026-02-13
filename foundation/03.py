from pydantic import BaseModel, Field, field_validator, model_validator,computed_field  #type: ignore
from typing import Optional, List, Dict

class User(BaseModel):
    username:str
    
    @field_validator('username')
    def username_length(cls,v):
        if len(v) < 3:
            raise ValueError('Username must be at least 3 characters long')
        return v
    
class SignupData(BaseModel):
    email: str
    password: str
    confirm_password: str
    
    @model_validator(mode='after')
    def password_match(self):
        if self.password != self.confirm_password:
            raise ValueError('Passwords do not match')
        return self
    
class Product(BaseModel):
    price: float
    quantity: int
    
    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.quantity



class Booking(BaseModel):
    user_id: int
    room_id:int
    nights: int=Field(...,ge=1)
    rate_per_night: float
    
    # @field_validator('nights')
    # def validate_nights(cls, v):
    #     if v <= 1:
    #         raise ValueError('Nights must be greater than 1')
    #     return v
    
    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night