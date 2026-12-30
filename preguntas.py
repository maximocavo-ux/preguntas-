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
        "pregunta": "Cual es el 5to planeta del sistema solar?",
        "opciones": ["Marte", "Jupiter", "Venus", "Saturno"],
        "respuesta": 1
    },
    {
        "id": 2,
        "pregunta": "Cual es el planeta mas cercano al Sol?",
        "opciones": ["Mercurio", "Venus", "Tierra", "Marte"],
        "respuesta": 0
    },
    {
        "id": 3,
        "pregunta": "Que planeta es conocido por sus grandes anillos visibles?",
        "opciones": ["Urano", "Neptuno", "Saturno", "Jupiter"],
        "respuesta": 2
    },
    {
        "id": 4,
        "pregunta": "Cual es el planeta mas grande del sistema solar?",
        "opciones": ["Tierra", "Saturno", "Neptuno", "Jupiter"],
        "respuesta": 3
    },
    {
        "id": 5,
        "pregunta": "Que planeta es conocido como el planeta rojo?",
        "opciones": ["Venus", "Marte", "Mercurio", "Urano"],
        "respuesta": 1
    },
    {
        "id": 6,
        "pregunta": "Cual es el planeta mas lejano del Sol en el sistema solar?",
        "opciones": ["Urano", "Saturno", "Neptuno", "Marte"],
        "respuesta": 2
    },
    {
        "id": 7,
        "pregunta": "Cual es el satelite natural de la Tierra?",
        "opciones": ["Fobos", "Titan", "La Luna", "Europa"],
        "respuesta": 2
    },
    {
        "id": 8,
        "pregunta": "Cual es el planeta mas caliente del sistema solar?",
        "opciones": ["Mercurio", "Venus", "Marte", "Jupiter"],
        "respuesta": 1
    }
]


repetidas = []





while len(repetidas) < 8:
    pregunta = sortear_pregunta(preguntas, repetidas)

    repetidas.append(pregunta["id"])
    print (pregunta["pregunta"])
    print(obtener_respuesta_correcta(pregunta))

