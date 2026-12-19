import discord

from datetime import datetime, timezone

from configs.constants import Constants

class ServerStatusSetup:

    def __init__(self, bot):
        self.bot = bot

        bot.add_listener(self.on_message, "on_message")


    async def on_message(self, message: discord.Message):

        if message.author.bot: return

        if not message.channel.id == Constants.EVO_STATUS_CHANNEL_ID: return

        if not message.content == "!evo_status_embed": return

        channel = self.bot.get_channel(Constants.EVO_STATUS_CHANNEL_ID)

        # Embed envoyé

        timestamp = int(datetime.now(timezone.utc).timestamp())

        embed = discord.Embed(
            title="EvoluCraft Statut",
            description=("Découvrez le **statut du serveur** directement dans ce salon ! Dès que le serveur ne sera **plus disponible**, vous pourrez utiliser la commande `/evo` pour **définir un statut** pour le serveur. Il permettra aux autres joueurs de savoir si le serveur est **ouvert / fermé** !\n\n"
                         f"**Statut :** {Constants.YES_EMOJI} En Ligne\n"
                         f"**Dernière modification :** <t:{timestamp}:R>"),
            colour=Constants.MAIN_COLOR
        )
        embed.set_footer(text="EvoluDonjons")

        await channel.send(embed=embed)