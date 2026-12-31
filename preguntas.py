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
    },
    {
        "id": 11,
        "categoria": "matematicas",
        "pregunta": "Cual es el resultado de 3^3 - 12 / 4 + 2 * (-3)?",
        "opciones": ["18", "24", "30", "-3"],
        "respuesta": 0
    },
    {
        "id": 12,
        "categoria": "matematicas",
        "pregunta": "Cuantos lados tiene un hexagono?",
        "opciones": ["5", "6", "7", "8"],
        "respuesta": 1
    },
    {
        "id": 13,
        "categoria": "matematicas",
        "pregunta": "Cual es el resultado de 7 x 8?",
        "opciones": ["54", "56", "58", "64"],
        "respuesta": 1
    },
    {
        "id": 14,
        "categoria": "matematicas",
        "pregunta": "Cual es el numero primo mas pequeno?",
        "opciones": ["0", "1", "2", "3"],
        "respuesta": 2
    },
    {
        "id": 15,
        "categoria": "matematicas",
        "pregunta": "Cuanto es el 25% de 200?",
        "opciones": ["25", "40", "50", "75"],
        "respuesta": 2
    },
    {
        "id": 16,
        "categoria": "matematicas",
        "pregunta": "Cual es el valor aproximado de Pi hasta dos decimales?",
        "opciones": ["3.12", "3.14", "3.16", "3.18"],
        "respuesta": 1
    },
    {
        "id": 17,
        "categoria": "historia",
        "pregunta": "En que ano llego Cristobal Colon a America?",
        "opciones": ["1492", "1500", "1485", "1512"],
        "respuesta": 0
    },
    {
        "id": 18,
        "categoria": "historia",
        "pregunta": "Quien fue el primer presidente de Estados Unidos?",
        "opciones": ["Abraham Lincoln", "Thomas Jefferson", "George Washington", "John Adams"],
        "respuesta": 2
    },
    {
        "id": 19,
        "categoria": "historia",
        "pregunta": "En que ano termino la Segunda Guerra Mundial?",
        "opciones": ["1942", "1945", "1948", "1950"],
        "respuesta": 1
    },
    {
        "id": 20,
        "categoria": "historia",
        "pregunta": "Que civilizacion antigua construyo las piramides de Giza?",
        "opciones": ["Maya", "Romana", "Egipcia", "Griega"],
        "respuesta": 2
    },
    {
        "id": 21,
        "categoria": "historia",
        "pregunta": "En que ano cayo el Muro de Berlin?",
        "opciones": ["1987", "1989", "1991", "1993"],
        "respuesta": 1
    },
    {
        "id": 22,
        "categoria": "historia",
        "pregunta": "Quien pinto el techo de la Capilla Sixtina?",
        "opciones": ["Leonardo da Vinci", "Rafael", "Donatello", "Miguel Angel"],
        "respuesta": 3
    },
    {
        "id": 23,
        "categoria": "historia",
        "pregunta": "Que pais regalo la Estatua de la Libertad a Estados Unidos?",
        "opciones": ["Reino Unido", "Espana", "Francia", "Italia"],
        "respuesta": 2
    },
    {
        "id": 24,
        "categoria": "historia",
        "pregunta": "Como se llamaba el primer hombre en pisar la Luna?",
        "opciones": ["Buzz Aldrin", "Neil Armstrong", "Yuri Gagarin", "Michael Collins"],
        "respuesta": 1
    },
    {
        "id": 25,
        "categoria": "geografia",
        "pregunta": "Cual es la capital de Australia?",
        "opciones": ["Sidney", "Melbourne", "Canberra", "Perth"],
        "respuesta": 2
    },
    {
        "id": 26,
        "categoria": "geografia",
        "pregunta": "Cual es la montana mas alta del mundo sobre el nivel del mar?",
        "opciones": ["K2", "Aconcagua", "Monte Everest", "Kilimanjaro"],
        "respuesta": 2
    },
    {
        "id": 27,
        "categoria": "geografia",
        "pregunta": "En que continente se encuentra Egipto?",
        "opciones": ["Asia", "Europa", "Africa", "Oceania"],
        "respuesta": 2
    },
    {
        "id": 28,
        "categoria": "geografia",
        "pregunta": "Cual es el pais mas grande del mundo por superficie?",
        "opciones": ["Canada", "China", "Estados Unidos", "Rusia"],
        "respuesta": 3
    },
    {
        "id": 29,
        "categoria": "geografia",
        "pregunta": "Cual es el oceano mas grande del planeta?",
        "opciones": ["Atlantico", "Indico", "Artico", "Pacifico"],
        "respuesta": 3
    },
    {
        "id": 30,
        "categoria": "geografia",
        "pregunta": "Que cordillera separa a Argentina de Chile?",
        "opciones": ["Los Alpes", "Los Andes", "Las Rocosas", "El Himalaya"],
        "respuesta": 1
    },
    {
        "id": 31,
        "categoria": "geografia",
        "pregunta": "Cual es la capital de Japon?",
        "opciones": ["Kioto", "Osaka", "Tokio", "Seul"],
        "respuesta": 2
    },
    {
        "id": 32,
        "categoria": "geografia",
        "pregunta": "Cual es el desierto calido mas grande del mundo?",
        "opciones": ["Gobi", "Atacama", "Kalahari", "Sahara"],
        "respuesta": 3
    },
    {
        "id": 33,
        "categoria": "arte y literatura",
        "pregunta": "Quien escribio 'Don Quijote de la Mancha'?",
        "opciones": ["Gabriel Garcia Marquez", "Miguel de Cervantes", "Jorge Luis Borges", "Lope de Vega"],
        "respuesta": 1
    },
    {
        "id": 34,
        "categoria": "arte y literatura",
        "pregunta": "Quien pinto 'La noche estrellada'?",
        "opciones": ["Pablo Picasso", "Claude Monet", "Vincent van Gogh", "Salvador Dali"],
        "respuesta": 2
    },
    {
        "id": 35,
        "categoria": "arte y literatura",
        "pregunta": "Quien es el autor de la saga 'Harry Potter'?",
        "opciones": ["J.R.R. Tolkien", "J.K. Rowling", "George R.R. Martin", "Stephen King"],
        "respuesta": 1
    },
    {
        "id": 36,
        "categoria": "arte y literatura",
        "pregunta": "Quien escribio la obra de teatro 'Romeo y Julieta'?",
        "opciones": ["William Shakespeare", "Charles Dickens", "Oscar Wilde", "Edgar Allan Poe"],
        "respuesta": 0
    },
    {
        "id": 37,
        "categoria": "arte y literatura",
        "pregunta": "En que museo se encuentra exhibida la 'Mona Lisa'?",
        "opciones": ["Museo del Prado", "Museo Britanico", "Museo del Louvre", "Museo Metropolitano"],
        "respuesta": 2
    },
    {
        "id": 38,
        "categoria": "arte y literatura",
        "pregunta": "Quien escribio 'Cien anos de soledad'?",
        "opciones": ["Mario Vargas Llosa", "Julio Cortazar", "Isabel Allende", "Gabriel Garcia Marquez"],
        "respuesta": 3
    },
    {
        "id": 39,
        "categoria": "arte y literatura",
        "pregunta": "Que pintor espanol es famoso por el cuadro 'Guernica'?",
        "opciones": ["Salvador Dali", "Pablo Picasso", "Joan Miro", "Francisco de Goya"],
        "respuesta": 1
    },
    {
        "id": 40,
        "categoria": "arte y literatura",
        "pregunta": "Como se llama el fiel escudero de Don Quijote?",
        "opciones": ["Sancho Panza", "Rocinante", "Dulcinea", "Lazarillo"],
        "respuesta": 0
    },
    {
        "id": 41,
        "categoria": "entretenimiento",
        "pregunta": "Como se llama el protagonista de la saga de videojuegos 'The Legend of Zelda'?",
        "opciones": ["Zelda", "Ganon", "Link", "Mario"],
        "respuesta": 2
    },
    {
        "id": 42,
        "categoria": "entretenimiento",
        "pregunta": "Que banda britanica compuso la cancion 'Bohemian Rhapsody'?",
        "opciones": ["The Beatles", "Pink Floyd", "Led Zeppelin", "Queen"],
        "respuesta": 3
    },
    {
        "id": 43,
        "categoria": "entretenimiento",
        "pregunta": "Cual es la pelicula mas taquillera de la historia sin ajustar por inflacion?",
        "opciones": ["Titanic", "Avengers: Endgame", "Avatar", "Star Wars"],
        "respuesta": 2
    },
    {
        "id": 44,
        "categoria": "entretenimiento",
        "pregunta": "En que ciudad ficticia vive Batman?",
        "opciones": ["Metropolis", "Gotham", "Star City", "Central City"],
        "respuesta": 1
    },
    {
        "id": 45,
        "categoria": "entretenimiento",
        "pregunta": "Como se llama el profesor de quimica protagonista de 'Breaking Bad'?",
        "opciones": ["Jesse Pinkman", "Saul Goodman", "Walter White", "Hank Schrader"],
        "respuesta": 2
    },
    {
        "id": 46,
        "categoria": "entretenimiento",
        "pregunta": "Que empresa creo la consola PlayStation?",
        "opciones": ["Nintendo", "Sega", "Microsoft", "Sony"],
        "respuesta": 3
    },
    {
        "id": 47,
        "categoria": "entretenimiento",
        "pregunta": "Quien dirigio la pelicula 'Jurassic Park' de 1993?",
        "opciones": ["James Cameron", "Steven Spielberg", "George Lucas", "Christopher Nolan"],
        "respuesta": 1
    },
    {
        "id": 48,
        "categoria": "entretenimiento",
        "pregunta": "Cual es el nombre del martillo de Thor en el universo Marvel?",
        "opciones": ["Stormbreaker", "Excalibur", "Mjolnir", "Gungnir"],
        "respuesta": 2
    },
    {
        "id": 49,
        "categoria": "deportes",
        "pregunta": "Cada cuantos anos se celebran los Juegos Olimpicos de Verano?",
        "opciones": ["2 anos", "3 anos", "4 anos", "5 anos"],
        "respuesta": 2
    },
    {
        "id": 50,
        "categoria": "deportes",
        "pregunta": "Cuantos jugadores tiene un equipo de futbol en el campo durante un partido?",
        "opciones": ["9", "10", "11", "12"],
        "respuesta": 2
    },
    {
        "id": 51,
        "categoria": "deportes",
        "pregunta": "En que deporte se destaca Michael Jordan?",
        "opciones": ["Beisbol", "Baloncesto", "Futbol americano", "Tenis"],
        "respuesta": 1
    },
    {
        "id": 52,
        "categoria": "deportes",
        "pregunta": "Que pais gano la Copa Mundial de Futbol de 2022?",
        "opciones": ["Francia", "Brasil", "Alemania", "Argentina"],
        "respuesta": 3
    },
    {
        "id": 53,
        "categoria": "deportes",
        "pregunta": "Cual es el unico torneo de Grand Slam de tenis que se juega sobre cesped?",
        "opciones": ["Roland Garros", "US Open", "Wimbledon", "Abierto de Australia"],
        "respuesta": 2
    },
    {
        "id": 54,
        "categoria": "deportes",
        "pregunta": "Cuantos puntos vale un tiro libre encestado en baloncesto?",
        "opciones": ["1 punto", "2 puntos", "3 puntos", "4 puntos"],
        "respuesta": 0
    },
    {
        "id": 55,
        "categoria": "deportes",
        "pregunta": "Que atleta tiene el record mundial de los 100 metros planos?",
        "opciones": ["Carl Lewis", "Usain Bolt", "Tyson Gay", "Yohan Blake"],
        "respuesta": 1
    },
    {
        "id": 56,
        "categoria": "deportes",
        "pregunta": "En que deporte se utiliza una raqueta y un volante o pluma?",
        "opciones": ["Tenis de mesa", "Squash", "Badminton", "Padel"],
        "respuesta": 2
    },
    {
        "id": 57,
        "categoria": "tecnologia",
        "pregunta": "Que significan las siglas CPU en informatica?",
        "opciones": ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing Unit"],
        "respuesta": 0
    },
    {
        "id": 58,
        "categoria": "tecnologia",
        "pregunta": "Quien fue uno de los fundadores de Apple junto a Steve Wozniak?",
        "opciones": ["Bill Gates", "Steve Jobs", "Elon Musk", "Jeff Bezos"],
        "respuesta": 1
    },
    {
        "id": 59,
        "categoria": "tecnologia",
        "pregunta": "Que lenguaje de programacion lleva el nombre de un grupo de comedia britanico?",
        "opciones": ["Java", "Ruby", "Python", "Swift"],
        "respuesta": 2
    },
    {
        "id": 60,
        "categoria": "tecnologia",
        "pregunta": "Que significa HTML?",
        "opciones": ["HyperText Markup Language", "HighTech Machine Learning", "Hyperlink Text Management", "Home Tool Markup Language"],
        "respuesta": 0
    },
    {
        "id": 61,
        "categoria": "tecnologia",
        "pregunta": "Cual es el sistema operativo movil desarrollado por Google?",
        "opciones": ["iOS", "Windows Phone", "Android", "Symbian"],
        "respuesta": 2
    },
    {
        "id": 62,
        "categoria": "tecnologia",
        "pregunta": "Cuantos bits hay en un byte?",
        "opciones": ["4", "8", "16", "32"],
        "respuesta": 1
    },
    {
        "id": 63,
        "categoria": "tecnologia",
        "pregunta": "Que empresa es duena de la plataforma GitHub?",
        "opciones": ["Google", "Amazon", "Meta", "Microsoft"],
        "respuesta": 3
    },
    {
        "id": 64,
        "categoria": "tecnologia",
        "pregunta": "Que protocolo se utiliza para navegar de forma segura en la web?",
        "opciones": ["HTTP", "FTP", "HTTPS", "SMTP"],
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


