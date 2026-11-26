from fastapi import FastAPI # type: ignore
import numpy as np
from enum import Enum
from typing import List,Optional
from pydantic import BaseModel,Field

class Priority(IntEnum):
    LOW=3
    MEDIUM=2
    HIGH=1

class TodoBase(BaseModel):
    todo_name:str=Field(...,min_length=3,max_length=512,description="Name of the todo")
    todo_description:str=Field(...,min_length=3,max_length=512,description="Description of the todo")
    priority:Priority=Field(default=Priority.LOW,description='Priority of the todod') #Instance of priority


class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    Todo_id:int=Field(...,description="Unique identifier of the todo")
    pass

class TodoUpdate(BaseModel):
    todo_name:Optional[str]=Field(None,min_length=3,max_length=512,description="Name of the todo")
    todo_description:Optional[str]=Field(None,min_length=3,max_length=512,description="Description of the todo")
    priority:Optional[Priority]=Field(default=Priority.LOW,description='Priority of the todod')



#PEFORMING CRUD OPERATIONS 
#Creating a sudo database to practice with
all_todos=[
    {
        "todo_id":1,
        "todo_name":"sport",
        "tod_description":"Play soccer"
    },
    {
        "todo_id":2,
        "todo_name":"study",
        "tod_description":"Study Calculus"
    },
    {
        "todo_id":2,
        "todo_name":"service",
        "tod_description":"Attend Tuesday services."
    }
]
app=FastAPI()

# GET ,POST,PUT,PATCH etc

@app.get("/")
def index():
    return {"Messsage":"Testing.."}

@app.get("/calculation")
def caclulation(number):
    return {"Solution":np.sqrt(int(number))}

@app.get("/todos/{todo_id}")
def get_todos(todo_id):
    for todo in all_todos:
        if todo['todo_id']==int(todo_id):
            return {"Result":todo}

@app.get("/todos/{first_n}")
def get_todos(first_n=None):
    if first_n==None:
        return all_todos
    else:
        return all_todos[0:int(first_n)]

@app.post("/todos", status_code=201)
def create_todos(todo: dict):
    existing_ids = [item["todo_id"] for item in all_todos]
    new_todo_id = int(np.max(existing_ids)) + 1 if existing_ids else 1

    new_todo = {
        "todo_id": new_todo_id,
        "todo_name": todo['todo_name'],
        "todo_description": todo['todo_description'],
    }
    all_todos.append(new_todo)
    return all_todos

#Updating todo by providing the id
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,updated_todo:dict):
    existing_id=[item['todo_id'] for item in all_todos]
    if existing_id==None:
        return {"Message":"The todo id doesnt exist"}
    else:
        for todo in all_todos:
            if todo['todo_id']==todo_id:
                todo['todo_name']=updated_todo['todo_name']
                todo['todo_description']=updated_todo['todo_description']
                return todo



#Deleting the todo by providing the todo_id
@app.delete("/todo/{todo_id}")
def delete_todo(todo_id:int):
    for index,todo in enumerate(all_todos):
        if todo['todo_id']==todo_id:
            deleted_todo=all_todos.pop(index)
            return {"Deleted Todo":deleted_todo}
    return "Error the todo_id doesnt exist."
        


