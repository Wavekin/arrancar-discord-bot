# fetch_utils.py

async def fetch(session, url, headers):
    try:
        async with session.get(url, headers=headers) as response:
            if response.status != 200:
                print(f"Ошибка при запросе к {url}. Статус: {response.status}")
                return None
            data = await response.json()
            # // translated from Russian
            return data
    except Exception as e:
        print(f"Произошла ошибка при запросе к {url}: {e}")
        return None