import secrets
import hashlib

def random_float() -> float:
    # Cryptographically strong uniform float in [0, 1).
    return secrets.randbelow(10**12) / 10**12

def commitment(server_seed: str) -> str:
    return hashlib.sha256(server_seed.encode()).hexdigest()

def new_server_seed() -> str:
    return secrets.token_hex(32)
