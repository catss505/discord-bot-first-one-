#METTATON (clases python)
import discord
from discord.ext import commands
from app1 import get_password

permissions = discord.Intents.default()
permissions.message_content = True

#PREFIX

mettaton = commands.Bot(command_prefix = "$", intents = permissions)

#EVENTS

@mettaton.event
async def on_ready():
    print(f"Bot en  linea {mettaton.user}")

@mettaton.command()
async def hola (ctx):
    await ctx.send("¡Hola! ¿En que puedo ayudarte hoy?")
@mettaton.command()
async def helpcommand (ctx):
    await ctx.send("comandos: hola, password.")
@mettaton.command()
async def password(ctx):
    await ctx.send("Ingresa la longitud de tu contraseña:")

    def verificar(message):
        return ctx.author == message.author
    
    answer = await mettaton.wait_for("message", check = verificar, timeout = 40.0)
    length = int(answer.content)
    result = get_password(length)
    await ctx.send (f"Tu contraseña generada es: || {result} ||")

#TOKEN

mettaton.run("TOKEN")