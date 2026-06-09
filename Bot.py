import discord 
import random
from discord.ext import commands 

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def inicio(ctx):
    await ctx.send("Hola, bienvenido a mi servidor!")

@bot.command()
async def suma(ctx, num1:int, num2:int):
    await ctx.send(f"La suma de {num1} con {num2} es {num1 + num2}")

@bot.command()
async def trivia(ctx, tema:str):
    dict_temas = {
        "ciencia": [
            {
                "pregunta": "¿Cuál es el planeta más grande del sistema solar?",
                "respuesta": "jupiter"
            }
        ],
        "videojuegos": [
            {
                "pregunta": "¿Cómo se llama el personaje principal de Hollow Knight?",
                "respuesta": "el caballero"
            }
        ]
    }
    if tema.lower() not in dict_temas:
        await ctx.send("No tenemos ese tema disponible!")
    import random 
    datos = random.choice(dict_temas[tema.lower()])
    await ctx.send(f"El tema que has escogido es {tema}")
    await ctx.send(f"La pregunta es {datos['pregunta']}")
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel
    try:
        respuesta = await bot.wait_for("message", check=check, timeout = 20.0)
        if respuesta.content.lower() == datos["respuesta"].lower():
            await ctx.send("Correcto, has acertado en la respuesta!")
        else: 
            await ctx.send(f"Incorrecto, la respuesta era {datos['respuesta']}")
    except TimeoutError:
        await ctx.send("Se te acabo el tiempo!")
@bot.command()
async def archivo(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"He recibido tu imagen y la guarde en {file_url} con {file_name}")
    else:
        await ctx.send("Olvidaste subir la imagen :(")
puntaje_jugador = 0
puntaje_bot =0 
@bot.command()
async def ppt(ctx):
    global puntaje_jugador, puntaje_bot

    opciones = ["piedra", "papel", "tijera"]

    await ctx.send("El juego acaba de comenzar, escribe piedra, papel, o tijera para jugar y salir para terminer!")

    while True:

        def verificar(mensaje):
            return mensaje.author == ctx.author and mensaje.channel == ctx.channel

        respuesta = await bot.wait_for("message", check=verificar)
        eleccion_jugador = respuesta.content.lower()

        if eleccion_jugador == "salir":
            await ctx.send("Gracias por jugar")
            await ctx.send(f"El jugador tiene{ puntaje_jugador } puntos")
            await ctx.send(f"El bot tiene { puntaje_bot } puntos")
            puntaje_bot=0
            puntaje_jugador=0
            break
        if eleccion_jugador not in opciones:
            await ctx.send("opcion no valida, escribe piedra, papel o tijera")
        eleccion_bot = random.choice(opciones)
        
        if eleccion_jugador == eleccion_bot:
            await ctx.send("Empate 🤝")
        elif (eleccion_jugador == "tijera" and eleccion_bot == "papel")or \
        (eleccion_jugador =="papel" and eleccion_bot == "piedra") or \
        (eleccion_jugador == "piedra" and eleccion_bot == "tijera"):
            await ctx.send("Ganaste🎉🥳")
            await ctx.send(f"Ganste con {eleccion_jugador} y el bot perdio con {eleccion_bot}")
            puntaje_jugador += 1
        else:
            await ctx.send("El bot gano🤖")
            await ctx.send("Oh no, el bot gano esta ronda🤖")
            puntaje_bot+=1

        if puntaje_jugador == 3:
            await ctx.send(f"Felicidades has ganado el juego con un puntaje de {puntaje_jugador}")
            break
        
        elif puntaje_bot == 3:
            await ctx.send(f"Oh no, el bot ha ganado con un puntaje de {puntaje_bot}")
            break

        await ctx.send(f"El puntaje del jugador es: {puntaje_jugador} y el puntaje del bot es {puntaje_bot}")
@bot.command()
async def adivina(ctx):
    numero = random.randint(1,20)
    intentos = 5
    await ctx.send(f"Adivina el numero entreo 1 y 20 tienes {intentos} intentos")
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    for i in range(intentos):
        try:
            msg = await bot.wait_for("message", check=check, timeout=30.0)
            intento = int(msg.content)

            if intento == numero:
                await ctx.send(f"Correcto, has adivinado el numero en el intento {i+1}")
            elif intento < numero:
                await ctx.send(f"El numero que quieres adivinar es mayor, te quedan {intentos -i} intentos")
            else:
                await ctx.send(f"El numero que quieres adivinar es menor, te quedan {intentos -i} intentos")
        except TimeoutError:
            await ctx.send("Se te acabo el timepo!")
    await ctx.send(f"Has perdido, el numero era: {numero}")





