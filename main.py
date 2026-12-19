from fastapi import FastAPI, Depends
from pydantic import BaseModel

app = FastAPI()

# def common_logic():
#     return {
#         "message": "Common logic executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)):
#     return data

def get_current_user():
    return{
        "name":"Alpana"
    }

@app.get("/profile")
def get_profile(user = Depends(get_current_user)):
    return user

@app.get("/dashboard")
def get_dashboard(user = Depends(get_current_user)):
    return user