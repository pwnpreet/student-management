from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str 
    course: str 
    semester: int

class StudentResponse(StudentCreate):
    id: int 

    class Config:
        orm_mode=True
