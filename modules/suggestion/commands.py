import discord
from discord import app_commands
from discord.ext import commands

from configs.constants import Constants

class SuggestionCommands(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="suggest_accept", description="Accepter une suggestion.")
    async def suggest_accept(self, interaction: discord.Interaction, message: str = "Aucun message n'a été saisi."):

        if not isinstance(interaction.user, discord.Member) or not any(role.id == Constants.KING_ROLE_ID for role in interaction.user.roles):
            await interaction.response.send_message(
                f"{Constants.NO_EMOJI} Tu n'as pas la permission de faire cette action !",
                ephemeral=True,
            )
            return


        await interaction.response.defer(ephemeral=True)

        embed = discord.Embed(
            title=f"Suggestion Acceptée ! {Constants.YES_EMOJI}",
            description=("La suggestion a été **acceptée** ! La fonctionnalité devra être **implémentée** dans les prochains jours.\n\n"
                         ""
                         f"**Acceptée par :** {interaction.user.mention}\n"
                         f"**Message :** {message}"),
            color=discord.Color.green())

        embed.set_footer(text="EvoluDonjons")

        await interaction.channel.send(embed=embed)
        await interaction.followup.send(f"{Constants.YES_EMOJI} Tu as accepté la suggestion avec succès !",ephemeral=True)





    @app_commands.command(name="suggest_refused", description="Refusé une suggestion.")
    async def suggest_refused(self, interaction: discord.Interaction, message: str = "Aucun message n'a été saisi."):

        if not isinstance(interaction.user, discord.Member) or not any(
                role.id == Constants.KING_ROLE_ID for role in interaction.user.roles):
            await interaction.response.send_message(
                f"{Constants.NO_EMOJI} Tu n'as pas la permission de faire cette action !",
                ephemeral=True,
            )
            return

        await interaction.response.defer(ephemeral=True)

        embed = discord.Embed(
            title=f"Suggestion Refusée ! {Constants.NO_EMOJI}",
            description=("La suggestion a été **refusée** ! N'hésite pas à lire **pourquoi** a t-elle été refusée.\n\n"
                         ""
                         f"**Refusée par :** {interaction.user.mention}\n"
                         f"**Message :** {message}"),
            color=discord.Color.red())

        embed.set_footer(text="EvoluDonjons")

        await interaction.channel.send(embed=embed)
        await interaction.followup.send(f"{Constants.YES_EMOJI} Tu as refusé la suggestion avec succès !", ephemeral=True)