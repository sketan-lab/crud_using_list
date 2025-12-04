from fastapi import FastAPI
from typing import List
from pydantic import BaseModel

app=FastAPI()

class Tea(BaseModel):
    id:int
    name:str
    origin:str

Teas:List[Tea]=[]

@app.get("/")
def read_root():
    return {'message':'Welcome to ReadRootapi'}

@app.get('/teas')
def get_teas():
    return Teas

@app.post('/teas')
def add_teas(tea:Tea):
    Teas.append(tea)
    return tea

@app.put("/teas/{tea_id}")
def update_tea(tea_id:int,updated_Tea:Tea):
    for index,tea in enumerate(Teas):
        if tea.id == tea_id:
            Teas[index]=updated_Tea
            return updated_Tea
        return {"Error":"Tea not found"}

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id:int):
    for index,tea in enumerate(Teas):
        if tea.id==tea_id:
            Teas.pop(index)
    return {"error":"Tea not found"}



