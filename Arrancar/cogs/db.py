import sqlite3

# // translated from Russian
conn = sqlite3.connect('faceit_bot.db')
cursor = conn.cursor()

# // translated from Russian
cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_stats (
        user_id INTEGER PRIMARY KEY,
        nickname TEXT NOT NULL,
        level INTEGER,
        kd REAL,
        avg INTEGER
    )
''')
conn.commit()

# // translated from Russian
def add_or_update_user(user_id, nickname, level, kd, avg):
    cursor.execute('''
        INSERT INTO user_stats (user_id, nickname, level, kd, avg)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(user_id) DO UPDATE SET
            nickname = excluded.nickname,
            level = excluded.level,
            kd = excluded.kd,
            avg = excluded.avg
    ''', (user_id, nickname, level, kd, avg))
    conn.commit()
    print(f"Данные для пользователя {nickname} добавлены или обновлены.")

# // translated from Russian
def get_user(user_id):
    cursor.execute('SELECT * FROM user_stats WHERE user_id = ?', (user_id,))
    user = cursor.fetchone()
    if user:
        return {
            'user_id': user[0],
            'nickname': user[1],
            'level': user[2],
            'kd': user[3],
            'avg': user[4]
        }
    return None

# // translated from Russian
def get_all_users():
    cursor.execute('SELECT * FROM user_stats')
    users = cursor.fetchall()
    return [{
        'user_id': user[0],
        'nickname': user[1],
        'level': user[2],
        'kd': user[3],
        'avg': user[4]
    } for user in users]