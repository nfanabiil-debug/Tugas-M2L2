import discord
from discord.ext import commands
import random
import os
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command('hello')
async def hello(ctx):
    await ctx.send('Apa yang akan kamu lakukan jika melihat sampah berserakan ddi tengah jalan? Tentu saja kamu akan menaruhnya ke tempat yang seharusnya kan? Kalau begitu, aku akan beri tau jenis-jenis tempat sampah yang perlu kamu ketahui! *Ketik lanjut untuk penjelasan berikutnya')

@bot.command('lanjut')
async def lanjut(ctx):
    with open('saran.txt', 'r', encoding='utf-8') as f:
        await ctx.send(f.read())

@bot.command('tempat')
async def tempat(ctx):
    with open(f'Images/Poster.jpg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)




bot.run("")