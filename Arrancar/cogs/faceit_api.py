import aiohttp
import asyncio
from cogs.token import FACEIT_API_KEY

async def fetch(session, url, headers):
    try:
        async with session.get(url, headers=headers) as response:
            if response.status != 200:
                return None
            return await response.json()
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

async def get_faceit_level(session, nickname):
    url = f"https://open.faceit.com/data/v4/players?nickname={nickname}"
    headers = {"Authorization": f"Bearer {FACEIT_API_KEY}"}
    data = await fetch(session, url, headers)
    if 'games' in data and 'cs2' in data['games']:
        return data['games']['cs2'].get('skill_level', None)
    return None

async def get_recent_matches(session, player_id, game_id='cs2', limit=100):
    url = f"https://open.faceit.com/data/v4/players/{player_id}/history"
    headers = {"Authorization": f"Bearer {FACEIT_API_KEY}"}
    params = f"?game={game_id}&offset=0&limit={limit}"
    full_url = url + params
    data = await fetch(session, full_url, headers)
    return data.get('items', [])

async def get_stats_from_matches(session, player_id, matches):
    total_kills = 0
    total_deaths = 0
    total_matches = len(matches)

    tasks = []
    for match in matches:
        match_id = match['match_id']
        url = f"https://open.faceit.com/data/v4/matches/{match_id}/stats"
        headers = {"Authorization": f"Bearer {FACEIT_API_KEY}"}
        tasks.append(fetch(session, url, headers))

    results = await asyncio.gather(*tasks)

    for data in results:
        if data:
            player_stats = next(
                (player for team in data['rounds'][0]['teams'] for player in team['players'] if player['player_id'] == player_id), 
                None
            )
            if player_stats:
                kills = int(player_stats['player_stats'].get('Kills', 0))
                deaths = int(player_stats['player_stats'].get('Deaths', 0))
                total_kills += kills
                total_deaths += deaths

    avg_kills = total_kills / total_matches if total_matches > 0 else 0
    kd_ratio = (total_kills / total_deaths) if total_deaths > 0 else 0

    return kd_ratio, round(avg_kills)