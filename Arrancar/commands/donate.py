import discord
from discord.ext import commands
from discord.ui import Button, View

# // translated from Russian
@commands.command(name="donate")
async def donate(ctx):
    # // translated from Russian
    donatepay_button = Button(label="Поддержать через DonatePay", style=discord.ButtonStyle.link, url="https://donatepay.eu/don/sh1zukey")
    buymeacoffee_button = Button(label="Поддержать через BuyMeACoffee", style=discord.ButtonStyle.link, url="https://buymeacoffee.com/sh1zukey")
    # // translated from Russian
    view = View()
    view.add_item(donatepay_button)
    view.add_item(buymeacoffee_button)

    # // translated from Russian
    await ctx.send("Вы можете поддержать проект с помощью одной из этих платформ:", view=view)