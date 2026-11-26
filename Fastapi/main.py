from fastapi import FastAPI # type: ignore
import numpy as np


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


