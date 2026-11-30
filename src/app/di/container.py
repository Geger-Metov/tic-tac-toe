from app.datasource.repository.game_repository import GameRepo
from app.datasource.service.game_service_impl import GameService
from app.datasource.storage.game_storage import GameStorage
from app.domain.service.game_interface import IGameService


class Container:
    """
    DI container. Creates and holds instances of all dependencies.
    Provides singleton behavior for the storage and services.
    """

    def __init__(self) -> None:
        # 1. Thread-safe storage (a single instance for the whole app)
        self._storage = GameStorage()

        # 2. Repository backed by the storage
        self._repo = GameRepo(self._storage)

        # 3. Business logic service implementing IGameService
        self._game_service: IGameService = GameService(self._repo)

    def get_game_service(self) -> IGameService:
        """Return a ready-to-use service."""
        return self._game_service
