from fastapi import FastAPI
from pydantic import BaseModel
from src.model import EpigeneticGate
app = FastAPI()
gate = EpigeneticGate()
class GateData(BaseModel):
    x: float
    freq: float
@app.post("/gate")
def process(data: GateData):
    return {"output": float(gate.process(data.x, data.freq)), "methylation": float(gate.methylation)}