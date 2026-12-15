import discord
from discord import Interaction

from configs.constants import Constants

class MajUi(discord.ui.Modal, title="Mise à Jour - Publication"):

    titre = discord.ui.TextInput(
        label="Titre",
        placeholder="Mise à Jour - #5",
        style=discord.TextStyle.short,
        required=True,
        max_length=256
    )

    description = discord.ui.TextInput(
        label="Description",
        placeholder="Ajout de la commande /donjon.",
        style=discord.TextStyle.paragraph,
        required=True,
        max_length=4000
    )

    def __init__(self, bot_type: bool):
        super().__init__()
        self.bot_type = bot_type

    async def on_submit(self, interaction: Interaction):

        if not interaction.channel.id == Constants.UPDATE_CHANNEL_ID:
            await interaction.response.send_message(f"{Constants.NO_EMOJI} Tu n'as pas la permission de faire cette action !", ephemeral=True)
            return

        embed = discord.Embed(
            title=self.titre.value.strip(),
            description=("Voici les **changements apportés** au serveur.\n\n" + self.description.value.strip()),
            color=discord.Color.red()
        )
        embed.set_footer(text="EvoluDonjons")

        if self.bot_type:
            embed = discord.Embed(
                title=self.titre.value.strip(),
                description=("Voici les **changements apportés** au bot.\n\n" + self.description.value.strip()),
                color=discord.Color.red()
            )

        embed.set_footer(text="EvoluDonjons")

        # Envoyer l'embed

        channel = interaction.guild.get_channel(Constants.UPDATE_CHANNEL_ID)

        await channel.send(embed=embed)

        await interaction.response.send_message(f"{Constants.YES_EMOJI} Le patch-note a été publié avec succès !", ephemeral=True)