import discord
from discord import app_commands
from discord.ext import commands

from configs.constants import Constants

class SetRoleCommand(commands.Cog):

    ROLES_AUTORISES = {

        Constants.LEVEL_0_ROLE_ID,
        Constants.LEVEL_10_ROLE_ID,
        Constants.LEVEL_25_ROLE_ID,
        Constants.LEVEL_40_ROLE_ID,
        Constants.LEVEL_50_ROLE_ID,
    }


    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="setrole", description="Choisir son rôle de niveau.")
    async def donjon(self, interaction: discord.Interaction, role: discord.Role):

        if role.id not in SetRoleCommand.ROLES_AUTORISES:
            await interaction.response.send_message("❌ Ce rôle n'est pas un rôle de donjon autorisé.", ephemeral=True)
            return

        await interaction.user.add_roles(role)

        embed = discord.Embed(
            description=f"{Constants.YES_EMOJI} Le rôle {role.mention} vous a été attribué !",
            color=Constants.COLOR_SUCCES)

        await interaction.response.send_message(embed=embed, ephemeral=True)