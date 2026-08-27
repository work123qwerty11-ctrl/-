import math
import secrets
from app.fair_rng import random_float

HOUSE_EDGE = 0.03

def play_case():
    # Transparent example distribution.
    r = random_float()
    if r < 0.60:
        return {"tier": "common", "multiplier": 0.5}
    if r < 0.90:
        return {"tier": "rare", "multiplier": 1.2}
    if r < 0.985:
        return {"tier": "epic", "multiplier": 3.0}
    return {"tier": "legendary", "multiplier": 10.0}

def create_mines_board(mines_count: int, cells: int = 25):
    # Mine positions are selected once at round creation and never changed
    # based on the player's clicks.
    positions = sorted(secrets.SystemRandom().sample(range(cells), mines_count))
    return positions

def mines_multiplier(mines_count: int, safe_picks: int, cells: int = 25):
    if safe_picks <= 0:
        return 1.0
    safe = cells - mines_count
    prob = 1.0
    for i in range(safe_picks):
        prob *= (safe - i) / (cells - i)
    return round((1.0 - HOUSE_EDGE) / prob, 4)

def play_upgrade(target_multiplier: float):
    win_probability = min(0.99, (1.0 - HOUSE_EDGE) / target_multiplier)
    win = random_float() < win_probability
    return {
        "win": win,
        "win_probability": win_probability,
        "multiplier": target_multiplier if win else 0.0,
    }

def crash_point():
    # Simple transparent crash distribution.
    # P(X >= x) ~= (1-edge)/x for x >= 1.
    u = max(random_float(), 1e-12)
    point = (1.0 - HOUSE_EDGE) / u
    return round(max(1.0, min(point, 1000.0)), 2)
