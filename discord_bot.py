import os
from dotenv import load_dotenv
import discord
from discord.ext import commands
import random

TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")

@bot.event
async def on_message(message):
    # Prevent the bot from replying to itself
    if message.author == bot.user:
        return

    # Replace with your exact Discord User ID
    YOUR_USER_ID = 846267528664580106

    if message.author.id == YOUR_USER_ID:
        # This sends a separate message in the channel without linking it
        x=random.randint(1,100)
        if x == 67:
            await message.channel.send("Silly Chud")

    # Allows normal !commands to continue working
    await bot.process_commands(message)

# Create the image command
@bot.command(name="vox")
async def send_image(ctx):
    # Specify the local filename or path to your image
    r=random.randint(1,4)
    filename = f"vox/{r}.jpg"

    try:
        # Open the file and wrap it in a discord.File object
        with open(filename, "rb") as fh:
            discord_file = discord.File(fh)
            # Send the file to the channel where the command was used
            await ctx.send(file=discord_file)

    except FileNotFoundError:
        # Error handling if the file is missing
        await ctx.send(f"Error: Could not find the file '{filename}' in the bot folder.")

bot.run(TOKEN)