import discord
import os
import requests
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default() # Permissões do Bot
intents.message_content = True
app = commands.Bot(command_prefix='!', intents=intents) # Essa veriavel vai ter todos as propriedades do bot

@app.event # Cria um evento # app serve para decorar uma função
async def on_ready(): # toda vez que o bot inicia esse evento é executado
    print('BOT INIT')

@app.event
async def brawhalla(msg):
    if msg.author.bot:
        return
    else:
        if msg == 'brawhalla':
            await msg.reply(msg.author.name)

@app.command()
async def ping(ctx):#ctx == context, ele guarda o contexto do comando, exemplo, user que chamou o comando
    print(f'User:{ctx.author} | Comannd:!ping | Canal:{ctx.channel}')
    await ctx.reply("Pong!")

@app.command()
async def hello(ctx):
    print(f'User:{ctx.author} | Comannd:!hello | Canal:{ctx.channel}')
    if ctx.author.name == 'cavalo.mamaco_89810':
        await ctx.reply('Vai se fuder diego, seu negro de merda')
    else:
        await ctx.reply(f"Hello, {ctx.author.name}")

@app.command()
async def cat(ctx):
    cat = os.getenv('cat')
    res = requests.get(
        "https://api.thecatapi.com/v1/images/search?limit=1",
        headers={"x-api-key": cat},
    )
    data = res.json()
    print(f'User:{ctx.author} | Comannd:!cat | Canal:{ctx.channel}')
    await ctx.reply(data[0]['url'])

@app.command()
async def repo(ctx):
    print(f'User:{ctx.author} | Comannd:!cat | Canal:{ctx.channel}')
    await ctx.reply('https://github.com/vortex1030/vortex-bot')

@app.command()
async def soma(ctx, text1:int, text2:int): # pega dois argumentos Exemplo: !soma <arg1> <arg2>
    text3 = text1 + text2
    await ctx.reply(text3)

#@app.command()
#async def repet(ctx, *, text): # tudo que for digitado na frente de !repet é argumento
    #await ctx.reply(text3)

app.run(os.getenv('token'))# codigo que indentifica seu bot de todos, com ele vc tem a permissao total pelo bot