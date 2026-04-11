# Asteroids

My version of the game.

## Run the game

### Prerequisites

- Python 3.13+
- `uv` installed

### Setup

Clone the repository
```bash
cd asteroids

uv sync
```

### Start

```bash
uv run main.py
```

## Controls

- `W` / `S`: move forward and backward
- `A` / `D`: rotate ship
- `Space`: shoot

### Notes

The project was started by following the backend developer course on Boot.dev.

#### ideas to improve it - still working on it
- [x] create a menu
- Add a scoring system
- Implement multiple lives and respawning
- Add an explosion effect for the asteroids
- Add acceleration to the player movement
- Make the objects wrap around the screen instead of disappearing
- Add a background image
- Create different weapon types
- Make the asteroids lumpy instead of perfectly round
- Make the ship have a triangular hit box instead of a circular one
- Add a shield power-up
- Add a speed power-up
- Add bombs that can be dropped
