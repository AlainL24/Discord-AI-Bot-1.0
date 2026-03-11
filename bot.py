import discord
from discord import app_commands
from discord.ext import commands
import os
from dotenv import load_dotenv

from research import research_topic
from ai import generate_answer

# Load your token from .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Intents
intents = discord.Intents.default()

# Create bot
bot = commands.Bot(command_prefix="!", intents=intents)

# On ready
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Slash commands synced: {len(synced)}")
    except Exception as e:
        print(f"Error syncing slash commands: {e}")

# Slash command /ask
@bot.tree.command(name="ask", description="Ask the AI anything")
async def ask(interaction: discord.Interaction, question: str):
    print(f"Command received: {question}")

    # Defer response to allow time for AI
    await interaction.response.send_message("🔎 Researching your question...")

    # Research
    research = research_topic(question)
    print(f"Research results: {len(research)} items")

    # Generate AI answer
    answer = generate_answer(question, research)
    print("AI response generated")

    # Format sources
    sources = "\n".join([r["link"] for r in research])
    response = f"""
**Answer**
{answer}

**Sources**
{sources}
"""

    # Send final message
    await interaction.channel.send(response)

# Run bot
bot.run(TOKEN)