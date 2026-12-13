import discord
from configs.constants import Constants

class WelcomeMessage:

    def __init__(self, bot):
        self.bot = bot

        self.bot.add_listener(self.on_member_join, "on_member_join")


    async def on_member_join(self, member: discord.Member):

        if member.bot: return

        channel = self.bot.get_channel(Constants.WELCOME_CHANNEL_ID)
        dungeon_channel = self.bot.get_channel(Constants.DUNGEON_CHANNEL_ID)

        embed = discord.Embed(
            title=f"Bienvenue {member.display_name}",
            description=(f"Nous sommes désormais **{member.guild.member_count}**."
                         f"C'est partis pour faire des {dungeon_channel.mention}."),
            color=discord.Color.green()
        )
        embed.set_footer(text="EvoluDonjons")
        embed.set_thumbnail(url=member.display_avatar.url)


        await channel.send(embed=embed)