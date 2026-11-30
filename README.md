# Tic-Tac-Toe API — v1 (archived)

> **This is the first version of the project and is no longer maintained.**
> The current version is **[tic-tac-toe-v3](https://github.com/Geger-Metov/tic-tac-toe-v3)**.
> See the [project history](https://github.com/Geger-Metov/tic-tac-toe-v3#project-history) for how it evolved.

A minimal REST API for playing tic-tac-toe against a computer that uses the **minimax** algorithm.
Built to learn FastAPI and a layered architecture with dependency injection.

## What it does

- `POST /game/{game_id}` — send the board after your move (you play `X`). The server checks that exactly one empty cell was changed, saves the move, and replies with the board after the computer's move.
- A new game is created automatically for an unknown `game_id`.
- Games are kept in memory (a thread-safe dictionary), so they are lost on restart.

## Architecture

```text
src/
├── main.py              # app factory, DI container in app.state
└── app/
    ├── domain/          # Game and Board models, service interface
    ├── datasource/      # in-memory storage, repository, minimax service implementation
    ├── web/             # route, request/response models, mappers
    └── di/              # dependency container
```

## Running

```bash
pip install -r requirements.txt
cd src
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for the Swagger UI.

## Limitations (addressed in later versions)

- In-memory storage, no database → **v2** added PostgreSQL, SQLAlchemy and Alembic.
- No users or authentication → **v2** added sign-up and Basic Auth, **v3** JWT with rotating refresh tokens.
- No tests → **v2** added unit and integration tests, **v3** CI, type checking and e2e tests.
