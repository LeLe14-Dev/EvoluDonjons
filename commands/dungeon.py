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
    async def donjon(self, interaction: discord.Interaction, role: discord.Role, rush: bool, msg: str):

        if role.id not in DonjonCommand.ROLES_AUTORISES:
            await interaction.response.send_message("❌ Ce rôle n'est pas un rôle de donjon autorisé.", ephemeral=True)
            return

        if rush:
            embed = discord.Embed(
                title=f"{interaction.user.display_name} va faire un donjon !",
                description=(f"**Rush :** Oui\n"
                             f"**Message :** {msg}"),
                color=discord.Color.green())
        else:
            embed = discord.Embed(
                title=f"{interaction.user.display_name} va faire un donjon !",
                description=(f"**Rush :** Non\n"
                             f"**Message :** {msg}"),
                color=discord.Color.green())



        embed.set_footer(text="EvoluDonjons")

        await interaction.response.send_message(content=f"{role.mention}", embed=embed, allowed_mentions = discord.AllowedMentions(roles=True))