import sqlite3
from Arrancar.cogs.db import get_all_users
with sqlite3.connect('faceit_bot.db') as conn:
    cursor = conn.cursor()
    
    # // translated from Russian
users = get_all_users()
for user in users:
    print(f"ID: {user['user_id']}, Никнейм: {user['nickname']}, Уровень: {user['level']}, КД: {user['kd']}, Среднее: {user['avg']}")