import discord
from discord import app_commands
from discord.ext import commands

class WikiCommand(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="wiki", description="Consultez le wiki de EvoluCraft.")
    async def wiki(self, interaction: discord.Interaction):

        embed = discord.Embed(
            title="EvoluCraft Wiki",
            description=("Accédez au **wiki** de EvoluCraft !\n\n"
                         ""
                         "**Accéder :** https://wiki.evolucraft.fr/"),
            color=discord.Color.green())

        await interaction.response.send_message(embed=embed)