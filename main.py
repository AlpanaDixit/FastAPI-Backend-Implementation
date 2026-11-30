from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_user(name:str):
    return {"name": name}

@app.post("/create-user")
def create_user(name: str, age: int):
    return {"name": name, "age": age}
