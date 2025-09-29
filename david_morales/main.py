from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI()

class Cita(BaseModel):
    id: Optional[int] = None
    mascota: str
    servicio: str
    fecha: str
    realizada: bool
    notas: Optional[str] = None

citas = []
cita_id_counter = 1

def get_cita_by_id(cita_id):
    for c in citas:
        if c['id'] == cita_id:
            return c
    return None

@app.post("/citas/", status_code=status.HTTP_201_CREATED)
def create_cita(cita: Cita):
    global cita_id_counter
    cita.id = cita_id_counter
    cita_id_counter += 1
    citas.append(cita.dict())
    return cita

@app.get("/citas/{cita_id}")
def get_cita(cita_id: int):
    cita = get_cita_by_id(cita_id)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return cita

@app.get("/citas/")
def list_citas():
    return citas

@app.patch("/citas/{cita_id}")
def update_cita(cita_id: int, data: dict):
    cita = get_cita_by_id(cita_id)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    for key, value in data.items():
        if key not in cita:
            raise HTTPException(status_code=422, detail="Campo inválido")
        cita[key] = value
    return cita

@app.delete("/citas/{cita_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cita(cita_id: int):
    global citas
    cita = get_cita_by_id(cita_id)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    citas = [c for c in citas if c['id'] != cita_id]
    return
