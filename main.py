from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def about():
    return {"message": "hello world"}

@app.get("/greet")
def greet():
    return {"message": "welcome to fastapi"}

@app.get("/greet")
def greet_name(name: str, year: int, age: Optional[int] = None):
    return {"message": f"welcome to fastapi, {name}. You are {age} years old. You were born in {year}."}


class student(BaseModel):
    name: str
    age: int
    roll: int
@app.post("/create_student")
def create_student(student: student):
 return{
        "name": student.name,
        "age": student.age,
        "roll": student.roll
    }