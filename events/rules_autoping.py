import discord

from configs.constants import Constants

class RulesAutoPing:

    def __init__(self, bot):
        self.bot = bot

        self.bot.add_listener(self.on_member_join, "on_member_join")


    async def on_member_join(self, member: discord.Member):
        if member.bot:
            return

        reglement_channel = self.bot.get_channel(Constants.RULES_CHANNEL_ID)

        msg = await reglement_channel.send(f"{member.mention}")
        await msg.delete(delay=0.5)