import discord
from discord.ext import commands, tasks
import asyncio

# // translated from Russian
from cogs.db import get_all_users  # // translated from Russian
from cogs.user_update import check_user_stats  # // translated from Russian

# // translated from Russian
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix='!', intents=intents)

@tasks.loop(minutes=30)
async def check_for_updates():
    guild = bot.get_guild(1279211462191218783)  # // translated from Russian
    
    if guild is None:
        print("Гильдия не найдена.")
        return

    text_channel = discord.utils.get(guild.text_channels, name='achievements')
    
    if not text_channel:
        print("Текстовый канал не найден.")
        return
    
    users = get_all_users()
    if not users:
        print("Нет пользователей для проверки.")
        return

    print("Начинаем проверку обновлений...")

    tasks = [check_user_stats(user['user_id'], guild, text_channel) for user in users]
    await asyncio.gather(*tasks)