import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    channel_id = 1521735154647699516  
    channel = bot.get_channel(channel_id)
    if channel:
        await channel.connect()
        print("Bot connected to voice channel successfully!")

bot.run("MTUzOTcxODIzNjYzMzMzMxMw.GGsT6A.XM3U7kI6PCvYP5H9Ms-fD4HJJ_gEbMzOcdWoPg")
