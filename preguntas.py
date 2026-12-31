import random

def obtener_respuesta_correcta(pregunta):
    return (pregunta["opciones"][pregunta["respuesta"]])

def sortear_pregunta(preguntas, repetidas):
    numero = random.randint(0, len(preguntas)-1)
    while preguntas[numero]["id"] in repetidas:
        numero = random.randint(0, len(preguntas)-1)
    return preguntas[numero]

preguntas = [
    {
        "id": 1,
        "categoria": "ciencia",
        "pregunta": "Cual es el 5to planeta del sistema solar?",
        "opciones": ["Marte", "Jupiter", "Venus", "Saturno"],
        "respuesta": 1
    },
    {
        "id": 2,
        "categoria": "ciencia",

        "pregunta": "Cual es el planeta mas cercano al Sol?",
        "opciones": ["Mercurio", "Venus", "Tierra", "Marte"],
        "respuesta": 0
    },
    {
        "id": 3,
        "categoria": "ciencia",
        "pregunta": "Que planeta es conocido por sus grandes anillos visibles?",
        "opciones": ["Urano", "Neptuno", "Saturno", "Jupiter"],
        "respuesta": 2
    },
    {
        "id": 4,
        "categoria": "ciencia",
        "pregunta": "Cual es el planeta mas grande del sistema solar?",
        "opciones": ["Tierra", "Saturno", "Neptuno", "Jupiter"],
        "respuesta": 3
    },
    {
        "id": 5,
        "categoria": "ciencia",
        "pregunta": "Que planeta es conocido como el planeta rojo?",
        "opciones": ["Venus", "Marte", "Mercurio", "Urano"],
        "respuesta": 1
    },
    {
        "id": 6,
        "categoria": "ciencia",
        "pregunta": "Cual es el planeta mas lejano del Sol en el sistema solar?",
        "opciones": ["Urano", "Saturno", "Neptuno", "Marte"],
        "respuesta": 2
    },
    {
        "id": 7,
        "categoria": "ciencia",
        "pregunta": "Cual es el satelite natural de la Tierra?",
        "opciones": ["Fobos", "Titan", "La Luna", "Europa"],
        "respuesta": 2
    },
    {
        "id": 8,
        "categoria": "ciencia",
        "pregunta": "Cual es el planeta mas caliente del sistema solar?",
        "opciones": ["Mercurio", "Venus", "Marte", "Jupiter"],
        "respuesta": 1
    },
    {
        "id": 9,
        "categoria": "matematicas",
        "pregunta": "Cual es la raiz cuadrada de 144?",
        "opciones": ["11", "12", "14", "16"],
        "respuesta": 1
    },
    {
        "id": 10,
        "categoria": "matematicas",
        "pregunta": "Si un triangulo tiene dos angulos de 60 grados, cuanto mide el tercero?",
        "opciones": ["45 grados", "90 grados", "60 grados", "30 grados"],
        "respuesta": 2
    }
]


def buscar_pregunta(preguntas, id_buscado):
    for pregunta in preguntas:
        if pregunta["id"] == id_buscado:
            return pregunta
        
def obtener_categorias(preguntas):
    categorias_del_juego = []
    for pregunta in preguntas:
        if pregunta["categoria"] not in categorias_del_juego:
            categorias_del_juego.append(pregunta["categoria"])
    return categorias_del_juego


def separar_por_categoria(preguntas,categoria_elegida):
    preguntas_separadas = []
    for pregunta in preguntas:
        if pregunta["categoria"] == categoria_elegida:
            preguntas_separadas.append(pregunta)

    return preguntas_separadas 

def sortear_categoria(categorias_del_juego, categorias_jugadas):
    categoria_por_jugar = random.choice(categorias_del_juego)
    while categoria_por_jugar in categorias_jugadas:
        categoria_por_jugar = random.choice(categorias_del_juego)
    return categoria_por_jugar


