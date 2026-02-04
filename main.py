from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class EMIRequest(BaseModel):
    principal: float
    rate: float
    tenure: int   # months

@app.post("/calculate-emi")
def calculate_emi(data: EMIRequest):
    P = data.principal
    R = data.rate
    N = data.tenure

    r = R / (12 * 100)

    emi = (P * r * (1 + r) ** N) / ((1 + r) ** N - 1)

    return {"emi": round(emi, 2)}
