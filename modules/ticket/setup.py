import discord
from configs.constants import Constants

from modules.ticket.select_options import TicketView

class TicketSetupCommand:

    def __init__(self, bot):
        self.bot = bot

        self.bot.add_listener(self.on_message, "on_message")
        self.bot.add_view(TicketView())


    async def on_message(self, message):

        if message.author.bot:
            return

        if not message.channel.id == Constants.TICKET_CHANNEL_ID:
            return

        if not message.content == "!ticket_embed":
            return


        channel = self.bot.get_channel(Constants.TICKET_CHANNEL_ID)

        embed = discord.Embed(
            title="EvoluDonjons - Système de Tickets",
            description=("Bienvenue dans le **système de ticket** du serveur !\n\n"
                         ""
                         "**1.** Choisissez une raison d'ouverture.\n"
                         "**2.** Décrivez votre problème.\n"
                         "**3.** Patientez jusqu'à ce que un membre du staff vous réponde !"),
            colour=discord.Colour.yellow()
        )

        await channel.send(embed=embed, view=TicketView())
        # de base y'avait ce message : await channel.send(f"{Constants.YES_EMOJI} Le panel de ticket à été placé avec succès !", ephemeral=True)