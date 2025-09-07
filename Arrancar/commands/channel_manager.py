import discord
from discord.ext import commands
from discord.ui import Button, View
import asyncio

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

# // translated from Russian
WAITING_CHANNEL_NAME = "Ожидание"

# // translated from Russian
game_chat_names = {
    "CS 2": "〘🔎〙cs2",
    "Dota 2": "〘🔎〙dota2",
    "Hunt: Showdown": "〘🔎〙hunt",
    "Apex": "〘🔎〙apex",
    "Minecraft": "〘🔎〙minecraft",
    "Fortnite": "〘🔎〙fortnite",
    "Pubg": "〘🔎〙pubg",
    "DeadLock": "〘🔎〙deadlock"
}

game_types = {
    "CS 2": ["Фейсит", "ММ Прайм", "Премьер", "Напарники"],
    "Dota 2": ["Рейтинг", "Турбо", "Кастом"],
    "DeadLock": ["Кооператив"],
    "Pubg": ["Сквад", "Дуо"],
    "Minecraft": ["Выживание", "Креатив", "Хардкор", "Моды", "Сервер"],
    "Fortnite": ["Сквад", "Дуо"],
    "Hunt: Showdown": ["Дуо", "Трио"],
    "Apex": ["Рейтинг", "Сквад", "Дуо", "Арена"]
}

# // translated from Russian
channel_owners = {}
channel_participants = {}
channel_games = {}  # // translated from Russian
channel_messages = {}

# // translated from Russian
@bot.command(name="search")
async def start_search(ctx):

    # // translated from Russian
    available_games = {
        "CS 2": "CS 2",
        "Dota 2": "Dota 2",
        "DeadLock": "DeadLock",
        "Pubg": "Pubg",
        "Minecraft": "Minecraft",
        "Fortnite": "Fortnite",
        "Hunt: Showdown": "Hunt: Showdown",
        "Apex": "Apex"
    }

    # // translated from Russian
    view = View()
    for game in available_games:
        button = Button(label=game, style=discord.ButtonStyle.green)

        async def game_callback(interaction, game=game):
            await choose_game_type(interaction, game, ctx.author)

        button.callback = game_callback
        view.add_item(button)

    # // translated from Russian
    await ctx.send("Выберите игру:", view=view, ephemeral=True)

# // translated from Russian
async def choose_game_type(interaction, game, user):
    # // translated from Russian
    view = View()
    for game_type in game_types.get(game, []):
        button = Button(label=game_type, style=discord.ButtonStyle.primary)

        async def game_type_callback(interaction, game_type=game_type):
            await choose_player_count(interaction, game, game_type, user)

        button.callback = game_type_callback
        view.add_item(button)

    # // translated from Russian
    await interaction.response.edit_message(content=f"Вы выбрали {game}. Теперь выберите тип игры:", view=view)

# // translated from Russian
async def choose_player_count(interaction, game, game_type, user):
    # // translated from Russian
    player_options = ["2 игрока", "3 игрока", "4 игрока", "5 игроков", "10 игроков", "Безлимит"]

    # // translated from Russian
    view = View()
    for option in player_options:
        button = Button(label=option, style=discord.ButtonStyle.blurple)

        async def player_count_callback(interaction, player_count=option):
            await wait_in_voice_channel(interaction, game, game_type, player_count, user)

        button.callback = player_count_callback
        view.add_item(button)

    # // translated from Russian
    await interaction.response.edit_message(content="Выберите количество игроков:", view=view)

# // translated from Russian
async def wait_in_voice_channel(interaction, game, game_type, player_count, user):
    # // translated from Russian
    guild = interaction.guild
    waiting_channel = discord.utils.get(guild.voice_channels, name=WAITING_CHANNEL_NAME)

    if waiting_channel is None:
        await interaction.response.send_message(f"Канал {WAITING_CHANNEL_NAME} не найден.", ephemeral=True)
        return

    # // translated from Russian
    invite = await waiting_channel.create_invite(max_age=300)
    join_button = Button(label="Подключиться к ожиданию", style=discord.ButtonStyle.green, url=invite.url)

    view = View()
    view.add_item(join_button)

    # // translated from Russian
    await interaction.response.edit_message(content="Нажмите на кнопку, чтобы подключиться к каналу Ожидание.", view=view)

    # // translated from Russian
    channel_games[user.id] = {
        "game": game,
        "game_type": game_type,
        "player_count": player_count
    }

    
async def update_channel_status(channel, message):
    # // translated from Russian
    if message is None:
        print(f"Сообщение для обновления статуса канала {channel.name} отсутствует")
        return

    # // translated from Russian
    await channel.guild.chunk()

    # // translated from Russian
    members = channel.members

    print(f"Обновление статуса канала {channel.name}. Текущее количество участников: {len(members)}")

    # // translated from Russian
    embed_color = 0x00ff00 if len(members) < channel.user_limit else 0xff0000
    status_text = f"В поиске команды +{channel.user_limit - len(members)}" if len(members) < channel.user_limit else "Канал заполнен"

    # // translated from Russian
    members_list = ""
    for member in members:
        emoji = "⭐" if member.id == channel_owners.get(channel.id) else "🔴"
        members_list += f"{emoji} {member.mention}\n"
    
    # // translated from Russian
    empty_slots = channel.user_limit - len(members)
    if empty_slots > 0:
        members_list += "🟢 Свободно\n" * empty_slots

    # // translated from Russian
    embed = discord.Embed(title=f"{channel.name}", description=status_text, color=embed_color)
    embed.add_field(name="Members", value=members_list, inline=False)

    # // translated from Russian
    await message.edit(embed=embed)


# // translated from Russian
async def delayed_update_channel_status(channel, delay=5):
    await asyncio.sleep(delay)
    if channel.id in channel_messages:
        await update_channel_status(channel, channel_messages[channel.id])


# // translated from Russian
@bot.event
async def on_voice_state_update(member, before, after):

    # // translated from Russian
    if after.channel and after.channel.id in channel_participants:
        await update_channel_status(after.channel, channel_messages[after.channel.id])
    
    # // translated from Russian
    if before.channel and before.channel.id in channel_participants:
        await update_channel_status(before.channel, channel_messages[before.channel.id])

    # // translated from Russian
    if after.channel and after.channel.name == WAITING_CHANNEL_NAME:
        guild = after.channel.guild
        category = after.channel.category

        # // translated from Russian
        if member.id in channel_games:
            game_type = channel_games[member.id]["game_type"]
            user_limit = int(channel_games[member.id]["player_count"].split()[0]) if channel_games[member.id]["player_count"] != "Безлимит" else None
        else:
            print(f"Не удалось найти параметры игры для пользователя {member.display_name}")
            return

        # // translated from Russian
        new_channel = await guild.create_voice_channel(
            name=f"{game_type} {member.display_name}",
            category=category,
            user_limit=user_limit,
            overwrites={
                guild.default_role: discord.PermissionOverwrite(
                    view_channel=True,        # // translated from Russian
                    connect=True,             # // translated from Russian
                    speak=True,               # // translated from Russian
                    use_voice_activation=True # // translated from Russian
                ),
                member: discord.PermissionOverwrite(
                    connect=True  # // translated from Russian
                )
            }
        )

        # // translated from Russian
        channel_owners[new_channel.id] = member.id
        await member.move_to(new_channel)
        await asyncio.sleep(1)  # // translated from Russian

        # // translated from Russian
        if new_channel.id not in channel_participants:
            channel_participants[new_channel.id] = set()
        channel_participants[new_channel.id].add(member.id)

        members = new_channel.members
        print(f"Создан новый канал: {new_channel.name} с {len(members)} участниками.")

        # // translated from Russian
        embed = discord.Embed(title=f"{new_channel.name}", description=f"В поиске команды +{new_channel.user_limit - len(members)}", color=0x00ff00)
        members_list = ""
        for m in members:
            emoji = "⭐" if m.id == channel_owners[new_channel.id] else "🔴"
            members_list += f"{emoji} {m.mention}\n"

        empty_slots = new_channel.user_limit - len(members)
        if empty_slots > 0:
            members_list += "🟢 Свободно\n" * empty_slots

        embed.add_field(name="Members", value=members_list, inline=False)

        # // translated from Russian
        game_chat_name = game_chat_names.get(channel_games[member.id]["game"], None)
        if game_chat_name:
            text_channel = discord.utils.get(guild.text_channels, name=game_chat_name)

            if text_channel is None:
                print(f"Не удалось найти текстовый канал '{game_chat_name}' для игры '{channel_games[member.id]['game']}'")
                return

            # // translated from Russian
            invite = await new_channel.create_invite(max_age=300)
            join_button = Button(label="Подключиться", style=discord.ButtonStyle.green, url=invite.url)
            kick_button = Button(label="Выгнать игрока", style=discord.ButtonStyle.red)
            close_channel_button = Button(label="Закрыть канал", style=discord.ButtonStyle.gray)
            open_channel_button = Button(label="Открыть канал", style=discord.ButtonStyle.green, disabled=True)

            view = View()
            view.add_item(join_button)
            view.add_item(kick_button)
            view.add_item(close_channel_button)
            view.add_item(open_channel_button)

            # // translated from Russian
            message = await text_channel.send(embed=embed, view=view)
            channel_messages[new_channel.id] = message
        else:
            print(f"Не удалось найти соответствующий текстовый канал для игры {channel_games[member.id]['game']}")
            return

        # // translated from Russian
        async def join_callback(interaction):
            try:
                await interaction.user.move_to(new_channel)
                await asyncio.sleep(1)
                await update_channel_status(new_channel, channel_messages[new_channel.id])
                await interaction.response.send_message(f"{interaction.user.mention} присоединился к каналу!", ephemeral=True)
            except discord.errors.HTTPException as e:
                await interaction.response.send_message("Не удалось подключиться к каналу.", ephemeral=True)
                print(f"Ошибка при подключении к каналу: {e}")
                await message.edit(embed=embed)

        async def kick_callback(interaction):
            if interaction.user.id == channel_owners[new_channel.id]:
                view = discord.ui.View()
                for m in new_channel.members:
                    if m.id != channel_owners[new_channel.id]:
                        button = Button(label=f"Кикнуть {m.display_name}", style=discord.ButtonStyle.red)

                        async def member_kick_callback(interaction, member=m):
                            await member.move_to(None)
                            await asyncio.sleep(1)
                            await update_channel_status(new_channel, channel_messages[new_channel.id])
                            await interaction.response.send_message(f"{member.display_name} был выгнан из канала.", ephemeral=True)

                        button.callback = member_kick_callback
                        view.add_item(button)

                await interaction.response.send_message("Выберите пользователя для кика:", view=view, ephemeral=True)
            else:
                await interaction.response.send_message("Только владелец канала может кикать пользователей.", ephemeral=True)

        async def close_channel_callback(interaction):
            if interaction.user.id == channel_owners[new_channel.id]:
            # // translated from Russian
                await new_channel.set_permissions(guild.default_role, connect=False, speak=True, use_voice_activation=True)
                close_channel_button.disabled = True
                open_channel_button.disabled = False
                await message.edit(view=view)
                await interaction.response.send_message("Канал закрыт для новых пользователей.", ephemeral=True)

        async def open_channel_callback(interaction):
            if interaction.user.id == channel_owners[new_channel.id]:
                # // translated from Russian
                await new_channel.set_permissions(guild.default_role, connect=True, speak=True, use_voice_activation=True)
                close_channel_button.disabled = False
                open_channel_button.disabled = True
                await message.edit(view=view)
                await interaction.response.send_message("Канал снова открыт для пользователей.", ephemeral=True)


        # // translated from Russian
        join_button.callback = join_callback
        kick_button.callback = kick_callback
        close_channel_button.callback = close_channel_callback
        open_channel_button.callback = open_channel_callback

        # // translated from Russian
        await delayed_update_channel_status(new_channel)

    # // translated from Russian
    # // translated from Russian
    if before.channel and before.channel.id in channel_participants:
        print(f"{member.display_name} покинул канал {before.channel.name}")

        # // translated from Russian
        if member.id in channel_participants[before.channel.id]:
            channel_participants[before.channel.id].remove(member.id)
            print(f"Удален участник: {member.display_name} из канала {before.channel.name}")

        # // translated from Russian
        if len(before.channel.members) == 0 and before.channel.id in channel_owners:
            print(f"Канал {before.channel.name} пуст. Удаляем его.")
            del channel_participants[before.channel.id]
            await before.channel.delete()
            if before.channel.id in channel_messages:
                await channel_messages[before.channel.id].delete()
                del channel_messages[before.channel.id]
            del channel_owners[before.channel.id]