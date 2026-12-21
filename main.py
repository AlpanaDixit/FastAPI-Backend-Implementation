from fastapi import FastAPI, Depends, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

# def common_logic():
#     return {
#         "message": "Common logic executed"
#     }

# @app.get("/home")
# def home(data = Depends(common_logic)):
#     return data

def verify_token(token: str = Header(None)):
    if token != "mysecretetoken":
        raise HTTPException(
            status_code= 401,
            detail="Unauthorized"
        )
    return{
        "user":"Authorized User"
    }

@app.get("/secure_data")
def secure_data(user = Depends(verify_token)):
    return {
        "message": "secured data accessed",
        "user": user
    }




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