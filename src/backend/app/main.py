from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from app.models import Base
from app.db import engine
from app.games import play_case, create_mines_board, play_upgrade, crash_point

app = FastAPI(title="Telegram Gaming Platform — Fair Demo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/api/games/config")
async def games_config():
    return {
        "house_edge": 0.03,
        "games": ["cases", "mines", "upgrade", "crash"],
        "fairness": "Outcomes are not modified after player input."
    }

@app.post("/api/games/case")
async def case():
    return play_case()

@app.post("/api/games/mines/new")
async def mines(mines: int = 3):
    return {"mines": create_mines_board(mines), "cells": 25}

@app.post("/api/games/upgrade")
async def upgrade(multiplier: float = 2.0):
    return play_upgrade(multiplier)

@app.post("/api/games/crash")
async def crash():
    return {"crash_point": crash_point()}

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    await ws.send_json({"type": "connected"})
    while True:
        data = await ws.receive_text()
        await ws.send_json({"type": "echo", "payload": data})
