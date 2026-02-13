from pydantic import BaseModel,ConfigDict, Field  #type: ignore
from typing import Optional, List, Dict 
from datetime import datetime

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    
class User(BaseModel):
    id: int
    name: str
    email: str
    address: Address
    created_at: datetime
    tags:List[str] = []  # List of tags associated with the user
    
    model_config = ConfigDict(json_encoders={datetime:lambda v: v.strftime("%Y-%m-%d %H:%M:%S")})  # Custom JSON encoder for datetime

user=User(
    id=1,  
    name="John Doe",
    email="john.doe@example.com",
    address=Address(
        street="123 Main St",
        city="Anytown",
        state="CA",
        zip_code="12345"
    ),
    created_at=datetime.now(),
    tags=["developer", "python"]
)


#using mode_dump() to get a dictionary representation of the model
user_dict = user.model_dump()
print(user_dict)

print("\n================\n")
#using model_dump_json() to get a JSON representation of the model
user_json = user.model_dump_json()  
print(user_json)