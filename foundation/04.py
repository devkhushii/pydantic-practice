from pydantic import BaseModel, Field  #type: ignore
from typing import Optional, List, Dict

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
    
class User(BaseModel):
    id: int
    name: str
    email: Optional[str] = None
    address: Address
    
class Comment(BaseModel):
    user_id: int
    
    content: str
    replies: Optional[List['Comment']] = None 
    
Comment.model_rebuild()  # This is needed to handle recursive models    


address=Address(
    street="123 Main St", 
    city="Springfield", 
    state="IL",
    zip_code="12345")

user=User(
    id=1,
    name="John Doe",
    address=address,)

comment=Comment(
    user_id=1,  
    content="This is a comment",
    replies=[
        Comment(
            user_id=2,
            content="This is a reply",
            replies=[
                Comment(
                    user_id=3,
                    content="This is a nested reply"
                )
            ]
        )
    ]
)