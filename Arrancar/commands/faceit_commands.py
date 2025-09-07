import discord
from discord.ext import commands
import aiohttp
from cogs.fetch_utils import fetch
from cogs.faceit_utils import format_faceit_level
from cogs.db import add_or_update_user  # // translated from Russian
from cogs.faceit_api import get_faceit_level, get_recent_matches, get_stats_from_matches  # // translated from Russian
from cogs.token import FACEIT_API_KEY

@commands.command(name='f')
async def faceit_info(ctx, nickname):

    async with aiohttp.ClientSession() as session:
        player_data_url = f"https://open.faceit.com/data/v4/players?nickname={nickname}"
        headers = {"Authorization": f"Bearer {FACEIT_API_KEY}"}
        player_data = await fetch(session, player_data_url, headers)

        if 'player_id' not in player_data:
            await ctx.send("Не удалось получить данные об игроке. Убедитесь, что никнейм правильный.")
            return

        player_id = player_data['player_id']
        faceit_nickname = player_data['nickname']

        level = await get_faceit_level(session, nickname)
        matches = await get_recent_matches(session, player_id, 'cs2', 100)
        kd, avg = await get_stats_from_matches(session, player_id, matches)

        if not matches:
            await ctx.send(f"У {ctx.author.mention} нет матчей в истории Faceit.")
            return

        # // translated from Russian
        if level is not None and kd is not None and avg is not None:
            add_or_update_user(ctx.author.id, nickname, level, kd, avg)
        else:
            await ctx.send(f"Не удалось получить полную информацию для пользователя {nickname}.")
            return

        # // translated from Russian
        embed = discord.Embed(
            title=f"Статистика игрока {faceit_nickname} на Faceit",
            description=f"Данные для {ctx.author.mention}",
            color=0x8B1EC3
        )
        embed.add_field(name="Faceit Level", value=f"{level}", inline=True)
        embed.add_field(name="KDRatio", value=f"{kd:.2f}", inline=True)
        embed.add_field(name="AverageKills", value=f"{avg}", inline=True)

        # // translated from Russian
        undefined_role = discord.utils.get(ctx.guild.roles, name="Undefined")
        if undefined_role in ctx.author.roles:
            await ctx.author.remove_roles(undefined_role)

        # // translated from Russian
        if level:
            role_name_level = format_faceit_level(level)
            role_level = discord.utils.get(ctx.guild.roles, name=role_name_level)

            if not role_level:
                role_level = await ctx.guild.create_role(name=role_name_level)

            for user_role in ctx.author.roles:
                if user_role.name.endswith("ʟᴠʟ") and user_role != role_level:
                    await ctx.author.remove_roles(user_role)

            await ctx.author.add_roles(role_level)
            embed.add_field(name="Новая роль", value=f"Присвоена роль: {role_name_level}", inline=False)

        # // translated from Russian
        if kd is not None:
            role_name_kd = f"K/D {kd:.1f}"
            role_kd = discord.utils.get(ctx.guild.roles, name=role_name_kd)

            if not role_kd:
                role_kd = await ctx.guild.create_role(name=role_name_kd)

            for user_role in ctx.author.roles:
                if user_role.name.startswith("K/D ") and user_role != role_kd:
                    await ctx.author.remove_roles(user_role)

            await ctx.author.add_roles(role_kd)
            embed.add_field(name="Новая роль по K/D", value=f"Присвоена роль: {role_name_kd}", inline=False)

        # // translated from Russian
        if avg:
            role_name_avg = f"Avg {avg}"
            role_avg = discord.utils.get(ctx.guild.roles, name=role_name_avg)

            if not role_avg:
                role_avg = await ctx.guild.create_role(name=role_name_avg)

            for user_role in ctx.author.roles:
                if user_role.name.startswith("Avg ") and user_role != role_avg:
                    await ctx.author.remove_roles(user_role)

            await ctx.author.add_roles(role_avg)
            embed.add_field(name="Новая роль по Avg", value=f"Присвоена роль: {role_name_avg}", inline=False)

        # // translated from Russian
        try:
            await ctx.author.edit(nick=faceit_nickname)
        except discord.Forbidden:
            embed.add_field(name="Изменение никнейма", value="У меня нет прав на изменение вашего никнейма.", inline=False)

        # // translated from Russian
        message = await ctx.send(embed=embed)