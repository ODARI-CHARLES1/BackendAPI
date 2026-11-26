from fastapi import FastAPI ,HTTPException# type: ignore
import numpy as np
from enum import IntEnum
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
    Todo(todo_id=1,todo_name='sports',todo_description='Playing football',priority=Priority.LOW)
]


app=FastAPI()

# GET ,POST,PUT,PATCH etc

@app.get("/")
def index():
    return {"Messsage":"Testing.."}

@app.get("/calculation")
def caclulation(number):
    return {"Solution":np.sqrt(int(number))}

@app.get("/todos/{todo_id}",response_model=Todo)
def get_todos(todo_id):
    for todo in all_todos:
        if todo.todo_id==int(todo_id):
            return todo

@app.get("/todos/{first_n}",response_model=List[Todo])
def get_todos(first_n=None):
    if first_n==None:
        return all_todos
    else:
        return all_todos[0:int(first_n)]
#Creating a todo list
@app.post("/todos", status_code=201,response_model=Todo)
def create_todos(todo: TodoCreate):
    existing_ids = [item["todo_id"] for item in all_todos]
    new_todo_id = int(np.max(existing_ids)) + 1 if existing_ids else 1

    new_todo=Todo(todo_id=new_todo_id,todo_name=todo.todo_name,todo_description=todo.todo_description,priority=todo.priority)

    all_todos.append(new_todo)
    return all_todos

#Updating todo by providing the id
@app.put("/todos/{todo_id}",response_model=Todo)
def update_todo(todo_id:int,updated_todo:TodoUpdate):
    existing_id=[item['todo_id'] for item in all_todos]
    if existing_id==None:
        raise HTTPException(404,"Todo Not Found")
    else:
        for todo in all_todos:
            if todo.todo_id==todo_id:
                todo.todo_name=updated_todo['todo_name']
                todo.todo_description=updated_todo['todo_description']
                return todo

#Deleting the todo by providing the todo_id
@app.delete("/todo/{todo_id}",response_model=Todo)
def delete_todo(todo_id:int):
    for index,todo in enumerate(all_todos):
        if todo.Todo_id==todo_id:
            deleted_todo=all_todos.pop(index)
            return deleted_todo
    raise HTTPException(404,"Todo Not Found")


