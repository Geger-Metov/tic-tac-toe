from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.domain.model.board import Board
from app.domain.model.game import Game
from app.domain.service.game_interface import IGameService
from app.web.mapper.domain_web_mapper import GameWebMapper
from app.web.model.request_model import GameRequest
from app.web.model.response_model import GameResponse

router = APIRouter(prefix="/game", tags=["game"])


def get_game_service(request: Request) -> IGameService:
    """Retrieve the service from the DI container stored in app.state."""
    container = request.app.state.container
    return container.get_game_service()


@router.post("/{game_id}", response_model=GameResponse)
async def make_move(
    game_id: UUID,
    request_data: GameRequest,
    service: IGameService = Depends(get_game_service),
):
    # 1. Ensure the UUIDs match
    if request_data.id != game_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Game ID in URL and body must match",
        )

    # 2. Map the request to the domain model
    incoming_game = GameWebMapper.request_to_domain(request_data)

    # 3. Load the game or create a new one
    try:
        current_game = service.get_game_by_id(game_id)
    except ValueError:
        # Game not found: create a new one with an empty board
        current_game = Game(id=game_id, board=Board.create_empty())
        # Save it to the repository (could go through a dedicated service method)
        service.save_game(current_game)  # or service.save_game(current_game)

    # 4. Validate the player's move
    if not service.validate_field(current_game, incoming_game):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid move: you can only change one empty cell to X",
        )

    # 5. Save the player's move
    service.save_game(incoming_game)  # or service.save_game(incoming_game)

    # 6. If the game is not over, get the computer's move
    if not service.is_game_over(incoming_game):
        updated_game = service.get_next_move(incoming_game)
    else:
        updated_game = incoming_game

    # 7. Return the response
    return GameWebMapper.domain_to_response(updated_game)
