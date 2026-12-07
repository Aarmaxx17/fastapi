''''
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

items = {}
#post
@app.post("/items/")
async def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item
    return {"id": item_id, "item": item}
#read
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return items.get(item_id, {"error": "Item not found"})
#update
@app.patch("/items/{item_id}")
async def update_item(item_id:int,item:Item):
    if item_id in items:
        items[item_id] = item
        return {"message": "Item updated","item":item}
    return {"error": "Item not found"}
#delete
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id in items:
        deleted_item = items.pop(item_id)
        return {
            "message": "Item deleted successfully",
            "item": deleted_item
        }
    return {"error": "Item not found"}'''

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Student Class
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float


# List to store students
students = []


# CREATE
@app.post("/students")
def add_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            return {"message": "Student already exists"}

    students.append(student)
    return {"message": "Student added successfully"}


# READ
@app.get("/students")
def get_students():
    return students


# READ - Search by roll number
@app.get("/students/{roll_no}")
def get_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s

    return {"message": "Student not found"}


# UPDATE
@app.put("/students/{roll_no}")
def update_student(roll_no: int, student: Student):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            students[i] = student
            return {"message": "Student updated successfully"}

    return {"message": "Student not found"}


# DELETE
@app.delete("/students/{roll_no}")
def delete_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            students.remove(s)
            return {"message": "Student deleted successfully"}

    return {"message": "Student not found"}