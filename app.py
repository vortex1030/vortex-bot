import discord
import os
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

app = commands.Bot(command_prefix='!', intents=intents)

@app.command()
async def ping(ctx):
    await ctx.send("Pong!")

app.run(os.getenv('token'))