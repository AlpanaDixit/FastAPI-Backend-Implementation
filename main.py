from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):
    id:int
    title:str
    completed:bool

@app.post('/todos')
def create_todo(todo: Todo):
    todos.append(todo)
    return {
        "message": "User is created",
        "data": todo
    }

@app.get('/todos')
def get_todo_list():
    return todos

@app.get("/todo/{todo_id}")
def get_todo(todo_id:int):
    # return todos[id]
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error":"todo not found"}