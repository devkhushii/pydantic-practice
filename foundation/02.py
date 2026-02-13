from pydantic import BaseModel, Field  #type: ignore
from typing import Optional,List, Dict

class Cart(BaseModel):
    user_id: int
    items: List[str]  
    quantities: Dict[str, int]  # Dictionary with string keys and integer values
    
class BlogPost(BaseModel):
    title: str
    content: str
    image_url: Optional[str] 
    
    
class Employee(BaseModel):
    id: int
    name: str = Field(
    ...,
    min_length=3,
    max_length=50,
    description="Name of the employee",
    json_schema_extra={"example": "John Doe"})
    department: Optional[str] = 'General'  
    salary: float = Field(...,ge=10000)  # Salary must be greater than or equal to 10000