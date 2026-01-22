from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.games import SGame, SGameAdd, SGameRate
from database import get_session
from repository import GameRepository

router = APIRouter(prefix="/games", tags=["games"])


@router.post("/", response_model=SGame,
             status_code=status.HTTP_201_CREATED)
async def add_game(data: SGameAdd,
                   session: AsyncSession = Depends(get_session)):
    """Add new game"""
    repo = GameRepository(session)
    game = await repo.add_game(data)

    return game


@router.get("/", response_model=list[SGame],
            status_code=status.HTTP_200_OK)
async def get_all(session: AsyncSession = Depends(get_session)):
    """Get all games"""
    repo = GameRepository(session)
    games = await repo.get_all()

    return games


@router.get("/{game_id}", response_model=SGame,
            status_code=status.HTTP_200_OK)
async def get_by_id(game_id: int,
                    session: AsyncSession = Depends(get_session)):
    """Get game by ID"""
    repo = GameRepository(session)
    game = await repo.get_by_id(game_id)
    if game is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Game not found")

    return game


@router.put("/{game_id}", response_model=SGame,
            status_code=status.HTTP_200_OK)
async def update(game_id: int,
                 data: SGameAdd,
                 session: AsyncSession = Depends(get_session)):
    """Update game by ID"""
    repo = GameRepository(session)
    game = await repo.update(game_id, data)
    if game is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Game not found")

    return game


@router.delete("/{game_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(game_id: int,
                 session: AsyncSession = Depends(get_session)):
    """Delete game by ID"""
    repo = GameRepository(session)
    game = await repo.get_by_id(game_id)
    if game is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Game not found")

    await repo.delete(game_id)


@router.patch("/{game_id}/finish", response_model=SGame,
              status_code=status.HTTP_200_OK)
async def mark_finished(game_id: int,
                        session: AsyncSession = Depends(get_session)):
    """Mark game as finished"""
    repo = GameRepository(session)
    game = await repo.mark_finished(game_id)
    if game is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Game not found")

    return game


@router.patch("/{game_id}/rate", response_model=SGame,
              status_code=status.HTTP_200_OK)
async def set_rating(game_id: int,
                     data: SGameRate,
                     session: AsyncSession = Depends(get_session),
                     ):
    """Set rating for game by ID"""
    repo = GameRepository(session)
    game = await repo.set_rating(game_id, data)
    if game is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Game not found")

    return game
