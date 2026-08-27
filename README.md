# Telegram Gaming Platform — Fair Demo

A full-stack starter repository for a Telegram Mini App gaming platform.

## Stack

- Backend: FastAPI, SQLAlchemy async, PostgreSQL
- Bot: aiogram 3
- Frontend: Vue 3 + Vite + Pinia
- Realtime: WebSocket
- Infra: Docker Compose + Nginx

## Important

This starter is intentionally designed as a **fair demo platform**:

- no forced losses;
- no hidden manipulation of game outcomes;
- no fake users or fake wins;
- no real-money deposits or withdrawals;
- no NFT/crypto custody;
- game probabilities are deterministic from server-side RNG rules and exposed in code.

It is suitable as a prototype, internal demo, or foundation for a legally reviewed product.

## Games included

- Cases
- Mines
- Upgrade
- Crash

## Quick start

1. Copy `.env.example` to `.env`.
2. Set `BOT_TOKEN`.
3. Run:

```bash
docker compose up --build
```

Backend: http://localhost:8000  
Frontend: http://localhost:5173  
API docs: http://localhost:8000/docs

## Repository layout

```text
src/
  backend/
  bot/
  frontend/
infra/
```
