import discord
from discord import app_commands
from discord.ext import commands

from datetime import datetime, timezone

from configs.constants import Constants

class ServerStatusCommand(commands.Cog):

    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="evo", description="Modifier le statut de EvoluCraft.")
    @app_commands.choices(
        statut=[
            app_commands.Choice(name=f"✅ En Ligne", value="online"),
            app_commands.Choice(name="⌛ Maintenance", value="maintenance"),
            app_commands.Choice(name=f"❌ Fermé", value="offline"),
            app_commands.Choice(name=f"💥 Crash", value="crash")
        ]
    )
    async def evo(self, interaction: discord.Interaction, statut: app_commands.Choice[str]):

        timestamp = int(datetime.now(timezone.utc).timestamp())

        embed = discord.Embed(
            title="EvoluCraft Statut",
            description=(
                "Découvrez le **statut du serveur** directement dans ce salon ! Dès que le serveur ne sera **plus disponible**, vous pourrez utiliser la commande `/evo` pour **définir un statut** pour le serveur. Il permettra aux autres joueurs de savoir si le serveur est **ouvert / fermé** !\n\n"
                f"**Statut :** {statut.name}\n"
                f"**Dernière modification :** <t:{timestamp}:R>"),
            colour=Constants.MAIN_COLOR
        )
        embed.set_footer(text="EvoluDonjons")

        # Récupérer le dernier message du salon

        target_message = None
        channel = interaction.guild.get_channel(Constants.EVO_STATUS_CHANNEL_ID)

        async for msg in channel.history(limit=20):
            if msg.author.id == self.bot.user.id and msg.embeds:
                target_message = msg
                break

        if target_message is not None:
            await target_message.edit(embed=embed)
            await interaction.response.send_message(f"{Constants.YES_EMOJI} Vous avez défini le statut sur \"{statut.name}\" !", ephemeral=True)
            return

        await interaction.response.send_message(f"{Constants.NO_EMOJI} Une erreur est survenue !",ephemeral=True)