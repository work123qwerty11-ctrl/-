# Architecture

## Services

### Backend
FastAPI API, game engine, persistence and WebSocket.

### Bot
Aiogram Telegram entry point that opens the Mini App.

### Frontend
Vue 3 / Vite single-page Mini App.

### PostgreSQL
Stores users and game history.

## Fairness rules

1. Outcomes are generated using cryptographically secure randomness.
2. Mines are committed at round creation and are not moved after clicks.
3. Upgrade probability is derived directly from the chosen multiplier.
4. Crash uses a fixed mathematical distribution.
5. There is no per-user loss targeting.
6. No fake wins, fake players or fake leaderboard entries.
