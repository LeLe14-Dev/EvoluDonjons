import discord
from discord import app_commands
from discord.ext import commands

from configs.constants import Constants

class TicketCloseCommand(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="close", description="Permet de fermer un ticket.")
    async def close(self, interaction: discord.Interaction):
        channel = interaction.channel

        if not channel.category.id == 1579564523348566107:
            await interaction.response.send_message(f"{Constants.NO_EMOJI} Tu n'as pas la permission de faire cette action !", ephemeral=True)
            return

        await interaction.response.send_message(f"{Constants.YES_EMOJI} Le ticket se ferme avec succès !", ephemeral=True)

        await channel.delete(reason=f"Fermeture Ticket -> par {interaction.user.name}")