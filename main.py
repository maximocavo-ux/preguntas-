from preguntas import sortear_pregunta, preguntas, buscar_pregunta, separar_por_categoria, obtener_categorias, sortear_categoria
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Messi es la cabra"}

@app.get("/pregunta")
async def obtener_pregunta():

    categorias_del_juego = obtener_categorias(preguntas)
    categoria_elegida = sortear_categoria(categorias_del_juego,[])
    preguntas_separadas = separar_por_categoria(preguntas, categoria_elegida)
    pregunta_elegida = sortear_pregunta(preguntas_separadas,[])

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

    if pregunta is None:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")

    return{"respuesta_correcta": datos.respuesta_elegida == pregunta["respuesta"]}



