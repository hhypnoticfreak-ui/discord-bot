import os
import discord
from discord.ext import tasks
from dotenv import load_dotenv
from datetime import time
from zoneinfo import ZoneInfo

load_dotenv()

TOKEN = os.getenv("TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(
    intents=intents,
    allowed_mentions=discord.AllowedMentions(everyone=True)
)

REMINDER_TIME = time(hour=14, minute=0, tzinfo=ZoneInfo("Europe/Amsterdam"))


# 🔔 This is your ONE reminder function (used everywhere)
async def send_reminder(channel):
    await channel.send("@everyone 🔔 Reminder!")


@tasks.loop(time=REMINDER_TIME)
async def daily_reminder():
    channel = client.get_channel(CHANNEL_ID)
    if channel:
        await send_reminder(channel)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    daily_reminder.start()


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.lower() == "!test":
        await send_reminder(message.channel)


client.run(TOKEN)