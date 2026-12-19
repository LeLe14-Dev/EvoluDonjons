import discord
from discord.ext import commands

from dotenv import load_dotenv

import os

# COMMANDS

from commands.rules_setup import RulesSetupCommand
from commands.staff_setup import StaffSetupCommand
from commands.wiki import WikiCommand
from commands.dungeon import DonjonCommand
from commands.set_role import SetRoleCommand

# EVENTS

from events.rules_autoping import RulesAutoPing
from events.welcome_message import WelcomeMessage

# MODULES
from modules.suggestion.suggestion import SuggestionSystem
from modules.suggestion.commands import SuggestionCommands
from modules.maj.maj_command import MajCommand

from modules.ticket.setup import TicketSetupCommand
from modules.ticket.close_command import TicketCloseCommand

from modules.evo_status.setup import ServerStatusSetup
from modules.evo_status.evo_command import ServerStatusCommand

class Main:

    def __init__(self):
        load_dotenv()

        print("[BOT] Démarrage du bot discord...")

        # Création du Bot
        self.bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())
        self.bot.setup_hook = self.setup_hook

        self.bot.add_listener(self.on_ready, "on_ready")


    # Lancement du bot
    def run(self):
        self.bot.run(os.getenv('DISCORD_TOKEN'))


    # Chargement des modules du bot
    async def setup_hook(self):
        print("[BOT] Chargement des modules...")

        RulesSetupCommand(self.bot)
        StaffSetupCommand(self.bot)
        await self.bot.add_cog(WikiCommand(self.bot))
        await self.bot.add_cog(DonjonCommand(self.bot))
        await self.bot.add_cog(SetRoleCommand(self.bot))

        RulesAutoPing(self.bot)
        WelcomeMessage(self.bot)

        # Modules customs

        SuggestionSystem(self.bot)
        await self.bot.add_cog(SuggestionCommands(self.bot))

        await self.bot.add_cog(MajCommand(self.bot))

        TicketSetupCommand(self.bot)
        await self.bot.add_cog(TicketCloseCommand(self.bot))

        ServerStatusSetup(self.bot)
        await self.bot.add_cog(ServerStatusCommand(self.bot))


        print("[BOT] Les modules ont été chargés !")

        print("[BOT] Synchronisation des commandes...")

        try:
            synced = await self.bot.tree.sync()
            print(f"[BOT] Commandes synchronisées : {len(synced)}")
        except Exception as e:
            print(f"Les commandes n'ont pas réussi à se synchroniser ! {e}")


    # Fin du lancement du bot
    async def on_ready(self):
        print("[BOT] Le bot a terminé de démarrer !")


if __name__ == '__main__':
    app = Main()
    app.run()