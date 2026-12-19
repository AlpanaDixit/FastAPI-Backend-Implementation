from fastapi import FastAPI, Depends
from pydantic import BaseModel

app = FastAPI()

def common_logic():
    return {
        "message": "Common logic executed"
    }

@app.get("/home")
def home(data = Depends(common_logic)):
    return data
