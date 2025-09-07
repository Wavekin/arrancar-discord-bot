import discord
from discord.ui import Button, View
from discord.ext import commands

# // translated from Russian
game_roles = {
    "CS 2": "CS 2",
    "Dota 2": "Dota 2",
    "Fortnite": "Fortnite",
    "Minecraft": "Minecraft",
    "Apex": "Apex",
    "Pubg": "Pubg",
    "DeadLock": "DeadLock",
    "Hunt: Showdown": "Hunt: Showdown"
}

# // translated from Russian
@commands.command(name="роль")
async def assign_role(ctx):
    # // translated from Russian
    view = View()

    for game, role_name in game_roles.items():
        button = Button(label=game, style=discord.ButtonStyle.primary)

        # // translated from Russian
        async def role_callback(interaction, role_name=role_name):
            role = discord.utils.get(ctx.guild.roles, name=role_name)

            # // translated from Russian
            if role is None:
                await interaction.response.send_message(f"Роль {role_name} не найдена на сервере.", ephemeral=True)
                return

            # // translated from Russian
            if role in interaction.user.roles:
                await interaction.user.remove_roles(role)
                await interaction.response.send_message(f"Роль {role_name} была удалена.", ephemeral=True)
            else:
                await interaction.user.add_roles(role)
                await interaction.response.send_message(f"Роль {role_name} была добавлена.", ephemeral=True)

        # // translated from Russian
        button.callback = role_callback
        view.add_item(button)

    # // translated from Russian
    await ctx.send("Выберите роль:", view=view)