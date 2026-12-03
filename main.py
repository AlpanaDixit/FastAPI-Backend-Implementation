from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    id:int
    title:str
    completed:bool

@app.post('/create_todo')
def create_todo(todo: Todo):
    todos.append(todo)
    return {
        "message": "User is created",
        "data": todo
    }

@app.get('/todo_list')
def get_todo_list():
    return todos

@app.get("/todo/{id:int}")
def get_todo(id):
    return todos[id]