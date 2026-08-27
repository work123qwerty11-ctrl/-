# API

## GET /health

Health check.

## GET /api/games/config

Returns game configuration.

## POST /api/games/case

Returns one case opening result.

## POST /api/games/mines/new?mines=3

Creates a 25-cell demo board with fixed mine positions.

## POST /api/games/upgrade?multiplier=2

Runs an upgrade attempt.

## POST /api/games/crash

Returns a crash point.

## WS /ws

Demo websocket.
