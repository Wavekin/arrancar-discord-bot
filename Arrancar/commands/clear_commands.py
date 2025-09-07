import discord
from discord.ext import commands

@commands.command(name='clear')
@commands.has_permissions(manage_messages=True)
async def clear_messages(ctx, amount: int):
    await ctx.message.delete()
    
    if amount < 1 or amount > 100:
        await ctx.author.send('Пожалуйста, введите число от 1 до 100.')
        return

    deleted = await ctx.channel.purge(limit=amount)
    await ctx.author.send(f'Удалено {len(deleted)} сообщений.')