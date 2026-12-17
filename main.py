from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserModel(BaseModel):
    name:str
    age:int
    password:str

class UserResponseModel(BaseModel):
    name:str
    age:int

@app.get("/user", response_model=UserResponseModel)
def get_user():
    
    return    {
            "name" :"Alpana ",
            "age": 29,
            "password": "123456"
        }