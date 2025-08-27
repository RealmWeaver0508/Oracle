import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
DATABASE_URL = os.getenv("DATABASE_URL")
GUILD_ID = int(os.getenv("GUILD_ID"))

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    try:
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        print("oracle-bot is online as", bot.user)
    except Exception as e:
        print(f"Error syncing commands: {e}")

# Help command
@bot.tree.command(name="help_oracle", description="Show Engagement: Trivia, Polls, Quotes, Facts commands")
async def help_oracle(interaction: discord.Interaction):
    embed = discord.Embed(title="🔮 Oracle Commands", color=discord.Color.green())
    embed.add_field(name="/poll", value="Create a poll with 2–10 options.", inline=False)
    embed.add_field(name="/trivia", value="Answer trivia questions for rewards.", inline=False)
    embed.add_field(name="/quote", value="Get a random server quote.", inline=False)
    embed.add_field(name="/fact", value="Learn a fact about the world of Enoch.", inline=False)
    await interaction.response.send_message(embed=embed, ephemeral=True)

bot.run(TOKEN)
