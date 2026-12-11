import discord
import os
import colorama
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

app = commands.Bot(command_prefix='!', intents=intents)

@app.command()
async def ping(ctx):
    print(f'User:{ctx.author} | Comannd: ping!')
    await ctx.send("Pong!")

app.run(os.getenv('token'))