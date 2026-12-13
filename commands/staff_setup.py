import discord
from configs.constants import Constants

class StaffSetupCommand:

    def __init__(self, bot):
        self.bot = bot

        self.bot.add_listener(self.on_message, "on_message")


    async def on_message(self, message):

        if message.author.bot:
            return

        if not message.channel.id == Constants.STAFF_CHANNEL_ID:
            return

        if not message.content == "!staff_embed":
            return


        channel = self.bot.get_channel(Constants.STAFF_CHANNEL_ID)

        empereur_role = message.guild.get_role(Constants.EMPEROR_ROLE_ID)
        roi_role = message.guild.get_role(Constants.KING_ROLE_ID)
        seigneur_role =message.guild.get_role(Constants.LORD_ROLE_ID)

        chevalier_role = message.guild.get_role(Constants.KNIGHT_ROLE_ID)


        embed = discord.Embed(
            title="Staff de EvoluDonjons",
            description=("Découvrez **l'équipe de modération** du serveur.\n\n"
                         ""
                         f"- {empereur_role.mention} : Owner du serveur\n"
                         f"- {roi_role.mention} : Administrateur du serveur\n"
                         f"- {seigneur_role.mention} : Support ticket\n\n" 
                         ""
                         f"{chevalier_role.mention} : Membre"
                         ),
            colour=Constants.MAIN_COLOR
        )

        msg = await channel.send(embed=embed)

        await msg.add_reaction("💼")