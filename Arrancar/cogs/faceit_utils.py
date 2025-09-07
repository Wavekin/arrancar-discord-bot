# faceit_utils.py

# // translated from Russian
superscript_map = str.maketrans("0123456789", "𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗")

def to_superscript(number):
    """Преобразует обычные цифры в математические цифры."""
    return str(number).translate(superscript_map)

def format_faceit_level(number):
    """Форматирует уровень Faceit с математическими цифрами в формате 'ʟᴠʟ 𝟏𝟎'."""
    return f"ʟᴠʟ {to_superscript(number)}"