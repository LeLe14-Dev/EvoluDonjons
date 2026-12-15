import discord
from discord import app_commands
from discord.ext import commands

from modules.maj.maj_ui import MajUi

class MajCommand(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="maj", description="Permet de publier un patch-note.")
    async def maj(self, interaction: discord.Interaction, bot: bool):
        await interaction.response.send_modal(MajUi(bot))