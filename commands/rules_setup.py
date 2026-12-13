import discord
from configs.constants import Constants

class RulesSetupCommand:

    def __init__(self, bot):
        self.bot = bot

        self.bot.add_listener(self.on_message, "on_message")


    async def on_message(self, message):

        if message.author.bot:
            return

        if not message.channel.id == Constants.RULES_CHANNEL_ID:
            return

        if not message.content == "!setup_rules":
            return


        channel = self.bot.get_channel(Constants.RULES_CHANNEL_ID)


        embed = discord.Embed(
            title="Règlement de EvoluDonjons",
            description=("Veuillez **accepter** le règlement en bas du message.\n\n"
                         ""
                         "**1. 📍 1. Général**\n"
                         "> - Votre comportement et votre langage se doivent d’être corrects et respectueux de tous.\n"
                         "> - Les contenus p*rnogr*pgique, religieux, politiques ainsi que les propos discriminatoires sont strictement interdits.\n"
                         "> - Les pseudonymes inappropriés (p*rnogr*phie, publicité, insultes, usurpation d'identité, etc.) sont strictement interdits.\n"
                         "> - Vous serez tenu seul responsable du contenu qui sera posté sur votre compte.\n"
                         "> - Toute utilisation d'un client modifié est interdite et conduira à un bannissement définitif de ce Discord.\n\n"
                         ""
                         "**💬 2. Salons**\n"
                         "> - Spam & Flood : Messages répétitifs, mentions abusives et spam d'emojis interdits.\n"
                         "> - Salons : Respectez les thèmes des différents canaux.\n"
                         "> - Contenus : Publications NSFW, choquantes, haineuses ou illégales interdites.\n"
                         "> - Vocaux : Cris,  bruits excessifs et perturbations volontaires interdits.\n\n"
                         "> - Publicité : Promotion de serveurs, Discord ou projets sans autorisation interdite.\n"
                         "> - Messages privés : Démarchage publicitaire non sollicité auprès des membres interdit.\n\n"
                         ""
                         "**🔒 3. Sécurité**\n"
                         "> - Arnaques : Phishing, faux concours, liens frauduleux et fichiers malveillants strictement interdits.\n"
                         "> - Confidentialité : Interdiction de divulguer les informations personnelles d'autrui.\n"
                         "> - Usurpation : Se faire passer pour un membre du staff ou un autre joueur est interdit.\n"
                         "> - Protection : Ne partagez jamais vos mots de passe ou codes de connexion.\n\n"
                         ""
                         "🛡️ 4. Modérations & Staff\n"
                         "> - Staff : Respectez les décisions de modération. Toute contestation se fait via ticket.\n"
                         "> - Sanctions : Avertissement, mute, expulsion ou bannissement selon la gravité.\n"
                         "> - Contournement : Les doubles comptes utilisés pour éviter une sanction sont interdits.\n"
                         "> - Le respect des règles officielles de Discord est obligatoire.\n\n"
                         ""
                         "_⚠️ Le staff peut sanctionner tout comportement nuisible, même non mentionné explicitement._"
                         ),
            colour=Constants.MAIN_COLOR
        )

        msg = await channel.send(embed=embed)

        await msg.add_reaction("✅")