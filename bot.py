import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot is ready: {bot.user}")

@bot.command()
async def اسرع(ctx):
    await ctx.send("🚀 يلا! مين الأسرع؟")

import os

bot.run(os.environ["DISCORD_TOKEN"])
