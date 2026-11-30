# main.py
from fastapi import FastAPI

from app.di.container import Container
from app.web.route.game_route import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Tic-Tac-Toe API",
        description="REST API for playing tic-tac-toe against a Minimax AI.",
        version="1.0.0",
        docs_url="/docs",  # Interactive Swagger UI docs
        redoc_url="/redoc",  # Alternative ReDoc docs
    )
    # Create the DI container and store it in the app state
    container = Container()
    app.state.container = container
    # Register the endpoint router
    app.include_router(router)
    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
