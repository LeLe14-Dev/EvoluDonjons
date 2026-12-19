import discord

from configs.constants import Constants

class TicketSelectOption(discord.ui.Select):

    def __init__(self):

        options = [
            discord.SelectOption(
                label="Demander un Grade",
                value="ask_rank",
                description="Vous souhaitez demander un grade.",
                emoji="⭐",
            ),
            discord.SelectOption(
                label="Signaler un Joueur",
                value="report_player",
                description="Vous souhaitez signaler un joueur.",
                emoji="⚠️",
            ),
            discord.SelectOption(
                label="Signaler un Bug",
                value="report_bug",
                description="Vous souhaitez signaler un bug.",
                emoji="👾",
            ),
            discord.SelectOption(
                label="Postuler Seigneur",
                value="recruitment",
                description="Vous souhaitez postuler staff.",
                emoji="💼",
            ),
            discord.SelectOption(
                label="Autre...",
                value="other",
                description="Vous avez autre chose à nous dire.",
                emoji="❓",
            ),
        ]
        super().__init__(
            placeholder="Choisissez une raison d'ouverture...",
            custom_id="evoludonjons.ticket.select_reason",
            options=options,
        )


    async def callback(self, interaction: discord.Interaction):

        await interaction.response.defer(ephemeral=True)

        if not interaction.channel.id == Constants.TICKET_CHANNEL_ID:
            await interaction.followup.send(f"{Constants.NO_EMOJI} Tu n'as pas la permission de faire cette action !", ephemeral=True)
            return

        self.guild = interaction.guild

        option = self.values[0]

        ticket_channel = interaction.guild.get_channel(Constants.TICKET_CHANNEL_ID)
        ticket_category = interaction.guild.get_channel(1579564523348566107)

        if option == "ask_rank":
            channel = await self.create_channel(interaction.user , f"grade-{interaction.user.name}", ticket_category, f"Nouveau Ticket -> {interaction.user.name} (ask_rank)")

            embed = discord.Embed(
                title=f"Ticket de {interaction.user.display_name}",
                description=(f"- **Raison :** Demande de Grade\n"
                             f"- **Staff Concerné :** {interaction.guild.get_role(Constants.EMPEROR_ROLE_ID).mention} {interaction.guild.get_role(Constants.KING_ROLE_ID).mention}\n\n"
                             "Pour **fermer le ticket**, utilisez la commande `/close`."),
                colour=discord.Colour.yellow()
            )
            await channel.send(embed=embed)

            await interaction.followup.send(f"{Constants.YES_EMOJI} Vous avez créé un ticket avec succès ! {channel.mention}", ephemeral=True)
            return


        if option == "report_player":
            channel = await self.create_channel(interaction.user, f"report-{interaction.user.name}", ticket_category,f"Nouveau Ticket -> {interaction.user.name} (report_player)")
            embed = discord.Embed(
                title=f"Ticket de {interaction.user.display_name}",
                description=(f"- **Raison :** Signaler un Utilisateur\n"
                             f"- **Staff Concerné :** {interaction.guild.get_role(Constants.EMPEROR_ROLE_ID).mention} {interaction.guild.get_role(Constants.KING_ROLE_ID).mention} {interaction.guild.get_role(Constants.LORD_ROLE_ID).mention}\n\n"
                             "Pour **fermer le ticket**, utilisez la commande `/close`."),
                colour=discord.Colour.yellow()
            )
            await channel.send(embed=embed)

            await interaction.followup.send(
                f"{Constants.YES_EMOJI} Vous avez créé un ticket avec succès ! {channel.mention}", ephemeral=True)
            return


        if option == "report_bug":
            channel = await self.create_channel(interaction.user, f"bug-{interaction.user.name}", ticket_category,f"Nouveau Ticket -> {interaction.user.name} (report_bug)")
            embed = discord.Embed(
                title=f"Ticket de {interaction.user.display_name}",
                description=(f"- **Raison :** Rapporter un Bug\n"
                             f"- **Staff Concerné :** {interaction.guild.get_role(Constants.EMPEROR_ROLE_ID).mention} {interaction.guild.get_role(Constants.KING_ROLE_ID).mention} {interaction.guild.get_role(Constants.LORD_ROLE_ID).mention}\n\n"
                             "Pour **fermer le ticket**, utilisez la commande `/close`."),
                colour=discord.Colour.yellow()
            )
            await channel.send(embed=embed)

            await interaction.followup.send(
                f"{Constants.YES_EMOJI} Vous avez créé un ticket avec succès ! {channel.mention}", ephemeral=True)
            return


        if option == "recruitment":
            channel = await self.create_channel(interaction.user, f"recrutement-{interaction.user.name}", ticket_category,f"Nouveau Ticket -> {interaction.user.name} (recruitment)")
            embed = discord.Embed(
                title=f"Ticket de {interaction.user.display_name}",
                description=(f"- **Raison :** Recrutement\n"
                             f"- **Staff Concerné :** {interaction.guild.get_role(Constants.EMPEROR_ROLE_ID).mention} {interaction.guild.get_role(Constants.KING_ROLE_ID).mention}\n\n"
                             "Pour **fermer le ticket**, utilisez la commande `/close`."),
                colour=discord.Colour.yellow()
            )
            await channel.send(embed=embed)

            await interaction.followup.send(
                f"{Constants.YES_EMOJI} Vous avez créé un ticket avec succès ! {channel.mention}", ephemeral=True)
            return


        if option == "other":
            channel = await self.create_channel(interaction.user, f"autre-{interaction.user.name}", ticket_category,f"Nouveau Ticket -> {interaction.user.name} (other)")
            embed = discord.Embed(
                title=f"Ticket de {interaction.user.display_name}",
                description=(f"- **Raison :** Autre...\n"
                             f"- **Staff Concerné :** {interaction.guild.get_role(Constants.EMPEROR_ROLE_ID).mention} {interaction.guild.get_role(Constants.KING_ROLE_ID).mention} {interaction.guild.get_role(Constants.LORD_ROLE_ID).mention}\n\n"
                             "Pour **fermer le ticket**, utilisez la commande `/close`."),
                colour=discord.Colour.yellow()
            )
            await channel.send(embed=embed)

            await interaction.followup.send(
                f"{Constants.YES_EMOJI} Vous avez créé un ticket avec succès ! {channel.mention}", ephemeral=True)
            return



    async def create_channel(self, member: discord.Member, name: str, category, reason: str):

        staff_role = self.guild.get_role(Constants.LORD_ROLE_ID)

        overwrites = {
            self.guild.default_role: discord.PermissionOverwrite(view_channel=False),
            member: discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
            ),
            self.guild.me: discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
                manage_channels=True,
            ),
        }

        if staff_role is not None:
            overwrites[staff_role] = discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
            )

        channel = await self.guild.create_text_channel(name=name, category=category, overwrites=overwrites,  reason=reason)

        return channel



class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)  # timeout=None pour que le menu ne se désactive jamais
        self.add_item(TicketSelectOption())