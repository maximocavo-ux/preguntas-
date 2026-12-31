from preguntas import sortear_pregunta, preguntas
from fastapi import FastAPI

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