from preguntas import sortear_pregunta, preguntas, buscar_pregunta
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Messi es la cabra"}

@app.get("/pregunta")
async def obtener_pregunta():
    pregunta_elegida = sortear_pregunta(preguntas,[])
    return {
        "id": pregunta_elegida["id"],
        "pregunta": pregunta_elegida["pregunta"],
        "opciones": pregunta_elegida["opciones"]
    }

class RespuestaJugador(BaseModel):
    respuesta_elegida: int
    id_pregunta: int

@app.post("/respuesta")
async def corregir_respuesta(datos: RespuestaJugador):
    pregunta = buscar_pregunta(preguntas ,datos.id_pregunta)
    return pregunta

    

