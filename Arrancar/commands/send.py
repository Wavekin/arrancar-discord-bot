from discord.ext import commands
from discord import File

# // translated from Russian
@commands.command(name='send')
async def send_image(ctx, image_number: int):
    # // translated from Russian
    if image_number < 1 or image_number > 10:
        await ctx.send("Пожалуйста, укажите номер от 1 до 10.")
        return
    
    # // translated from Russian
    images = {
        1: r'C:\Users\ukrop\Pictures\Discord\Gif\Донат.gif',
        2: r'C:\Users\ukrop\Pictures\Discord\Gif\РОЛИ.gif',
        3: r'C:\Users\ukrop\Pictures\Discord\Gif\Инфо.gif',
        4: r'C:\Users\ukrop\Pictures\Discord\Gif\Карта.gif',
        5: r'C:\Users\ukrop\Pictures\Discord\Gif\Команда.gif',
        6: r'C:\Users\ukrop\Pictures\Discord\Gif\Команды.gif',
        7: r'C:\Users\ukrop\Pictures\Discord\Gif\Предложения.gif',
    }

    # // translated from Russian
    file_path = images.get(image_number)
    if not file_path:
        await ctx.send(f"Изображение для номера {image_number} не найдено.")
        return

    # // translated from Russian
    file = File(file_path, filename=f'image{image_number}.gif')

    # // translated from Russian
    await ctx.send(file=file)