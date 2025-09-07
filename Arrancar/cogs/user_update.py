import discord
import aiohttp
from cogs.faceit_api import get_faceit_level, get_recent_matches, get_stats_from_matches
from cogs.db import get_user, add_or_update_user

async def check_user_stats(user_id, guild, text_channel):
    stats = get_user(user_id)
    if not stats:
        return

    member = guild.get_member(user_id)
    if not member:
        return

    nickname = stats['nickname']

    async with aiohttp.ClientSession() as session:
        new_level = await get_faceit_level(session, nickname)
        matches = await get_recent_matches(session, stats['nickname'], 'cs2', 100)
        new_kd, new_avg = await get_stats_from_matches(session, stats['nickname'], matches)

    updated = False

    if new_level and new_level != stats['level']:
        await update_role(member, guild, text_channel, 'lvl', stats['level'], new_level)
        stats['level'] = new_level
        updated = True

    if new_kd and new_kd != stats['kd']:
        await update_role(member, guild, text_channel, 'K/D', f"{stats['kd']:.1f}", f"{new_kd:.1f}")
        stats['kd'] = new_kd
        updated = True

    if new_avg and new_avg != stats['avg']:
        await update_role(member, guild, text_channel, 'Avg', stats['avg'], new_avg)
        stats['avg'] = new_avg
        updated = True

    if updated:
        add_or_update_user(user_id, nickname, stats['level'], stats['kd'], stats['avg'])

async def update_role(member, guild, text_channel, role_type, old_value, new_value):
    old_role = discord.utils.get(guild.roles, name=f"{role_type} {old_value}")
    new_role = discord.utils.get(guild.roles, name=f"{role_type} {new_value}")

    if old_role:
        await member.remove_roles(old_role)
    if not new_role:
        new_role = await guild.create_role(name=f"{role_type} {new_value}")
    await member.add_roles(new_role)

    await text_channel.send(f"{member.mention}, твой {role_type} изменился с {old_value} на {new_value}.")