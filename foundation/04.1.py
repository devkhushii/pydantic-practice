from pydantic import BaseModel, Field  #type: ignore
from typing import Optional, List, Dict

class Lesson(BaseModel):
    title: str
    description: Optional[str] = None
    duration: int  # Duration in minutes
    resources: List[str] = []  # List of resource URLs
    
    
class Module(BaseModel):
    name: str
    lessons: List[Lesson] = []  # List of lessons in the module
    prerequisites: Optional[List[str]] = None  # List of prerequisite modules
    
    
class Course(BaseModel):
    title: str
    description: Optional[str] = None
    modules: List[Module] = []  # List of modules in the course
    

Course.model_rebuild()  # Rebuild the model to ensure all fields are properly initialized  (not neccessary here bcz we are not doing forward referencing)

course = Course(
    title="Python Programming", 
    description="A comprehensive course on Python programming.",
    modules=[
        Module(
            name="Introduction to Python",
            lessons=[
                Lesson(
                    title="Getting Started",
                    description="Introduction to Python and its features.",
                    duration=30,
                    resources=["https://example.com/getting-started"]
                ),
                Lesson(
                    title="Data Types",
                    duration=45,
                    resources=["https://example.com/data-types"]
                )
            ],
            prerequisites=["Basic Programming Knowledge"]
        ),
        Module(
            name="Advanced Python",
            lessons=[
                Lesson(
                    title="Decorators and Generators",
                    duration=60
                )
            ]
        )
    ])