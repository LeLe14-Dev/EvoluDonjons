import discord
from discord import app_commands
from discord.ext import commands

from configs.constants import Constants

class DonjonCommand(commands.Cog):

    ROLES_AUTORISES = {

        Constants.LEVEL_0_ROLE_ID,
        Constants.LEVEL_10_ROLE_ID,
        Constants.LEVEL_25_ROLE_ID,
        Constants.LEVEL_40_ROLE_ID,
        Constants.LEVEL_50_ROLE_ID,
    }


    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="donjon", description="Mentionnez un rôle de donjon.")
    async def donjon(self, interaction: discord.Interaction, role: discord.Role, rush: bool):

        if role.id not in DonjonCommand.ROLES_AUTORISES:
            await interaction.response.send_message("❌ Ce rôle n'est pas un rôle de donjon autorisé.", ephemeral=True)
            return

        embed = discord.Embed(
            description=f"🏰 {interaction.user.mention} a trouvé un donjon !",
            color=discord.Color.green())

        if rush:
            embed = discord.Embed(
                description=f"🏰 {interaction.user.mention} va faire un rush de donjon !",
                color=discord.Color.green()
            )

        await interaction.response.send_message(content=f"{role.mention}", embed=embed)