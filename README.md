# 🤖 Arrancar — Discord bot (GPT + FACEIT utilities)

Arrancar is a Discord bot with GPT features and FACEIT helpers (levels, stats, roles).
Built with `discord.py`, `aiohttp`, and external APIs.

## Features
- Slash & prefix commands
- FACEIT stats utilities (K/D, averages, roles)
- Async HTTP via `aiohttp`
- Cog-based modular structure (`Arrancar/cogs`, `Arrancar/commands`)

## Setup
```bash
pip install -r requirements.txt
```

Create a `.env` (see `.env.example`):
```env
DISCORD_TOKEN=your-discord-bot-token
FACEIT_API_KEY=your-faceit-api-key
```

Then run:
```bash
python -m Arrancar.main
# or
python Arrancar/main.py
```

## Security
Do NOT commit real tokens. This template uses `.env` and `dotenv`.

## License
MIT
