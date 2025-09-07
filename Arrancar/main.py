import discord
from discord.ext import commands, tasks
from discord.ui import Button, View
import os  # // translated from Russian

# // translated from Russian
from cogs.db import add_or_update_user, get_all_users, get_user
from cogs.fetch_utils import fetch
from commands.channel_manager import start_search, on_voice_state_update  # // translated from Russian
from cogs.token import DISCORD_TOKEN  # // translated from Russian

# // translated from Russian
from commands.faceit_commands import faceit_info
from commands.clear_commands import clear_messages
from commands.check_updates import check_for_updates
from commands.send import send_image
from commands.role import assign_role
from commands.donate import donate

# // translated from Russian
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
intents.voice_states = True

# // translated from Russian
bot = commands.Bot(command_prefix='!', intents=intents)

# // translated from Russian
bot.add_command(faceit_info)
bot.add_command(clear_messages)
bot.add_command(send_image)
bot.add_command(start_search)  # // translated from Russian
bot.add_listener(on_voice_state_update)
bot.add_command(assign_role)
bot.add_command(donate)

# // translated from Russian
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    check_for_updates.start()  # // translated from Russian

# // translated from Russian
if DISCORD_TOKEN is None:
    raise ValueError("Токен Discord не найден в переменных окружения!")

# // translated from Russian
bot.run(DISCORD_TOKEN)