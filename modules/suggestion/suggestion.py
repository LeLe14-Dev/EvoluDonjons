import discord

from configs.constants import Constants


class SuggestionSystem:

    def __init__(self, bot):
        self.bot = bot

        self.bot.add_listener(self.on_message, "on_message")


    async def on_message(self, message):

        if message.author.bot: return

        channel = message.channel

        if channel.id == Constants.SUGGESTION_CHANNEL_ID:
            suggestion = message.content

            embed = discord.Embed(
                title = "Suggestion de " + message.author.display_name,
                description = suggestion + "\n\n**Ajoutez une ✅ ou une ❌ pour donner votre avis.**",
                colour = Constants.MAIN_COLOR
            )
            embed.set_footer(text="EvoluDonjons")

            # Envoyer le message

            await message.delete()

            msg = await channel.send(embed=embed)

            await msg.add_reaction("✅")
            await msg.add_reaction("❌")

            thread = await msg.create_thread(
                name=f"Suggestion de {message.author.display_name}"[:100],  # Max 100 caractères
                auto_archive_duration=10080,  # Archivage auto : 60, 1440 (24h), 4320 (3j) ou 10080 (7j)
            )