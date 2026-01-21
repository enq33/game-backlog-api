from sqlalchemy.ext.asyncio import AsyncSession
from models.games import Game
from schemas.games import SGameAdd, SGameRate
from sqlalchemy import select


class GameRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_game(self, data: SGameAdd):
        """Add new game"""
        data_dict = data.model_dump()
        game = Game(**data_dict)
        self.session.add(game)
        await self.session.commit()
        await self.session.refresh(game)

        return game

    async def get_all(self):
        """Get all games"""
        query = select(Game)
        result = await self.session.execute(query)
        game_models = result.scalars().all()

        return game_models

    async def get_by_id(self, game_id: int):
        """Get game by ID"""
        query = select(Game).where(Game.id == game_id)
        result = await self.session.execute(query)
        game_model = result.scalars().first()

        return game_model

    async def update(self, game_id: int, data: SGameAdd):
        """Update game by ID"""
        game = await self.get_by_id(game_id)
        if game is None:
            return None

        data_dict = data.model_dump()
        for field, value in data_dict.items():
            setattr(game, field, value)

        await self.session.commit()
        await self.session.refresh(game)

        return game

    async def delete(self, game_id: int):
        """Delete game by ID"""
        game = await self.get_by_id(game_id)
        if game is None:
            return None

        await self.session.delete(game)
        await self.session.commit()

        return None

    async def mark_finished(self, game_id: int):
        """Mark game as finished"""
        game = await self.get_by_id(game_id)
        if game is None:
            return None

        game.is_finished = True
        await self.session.commit()
        await self.session.refresh(game)

        return game

    async def set_rating(self, game_id: int, data: SGameRate):
        """Set rating for game by ID"""
        game = await self.get_by_id(game_id)
        if game is None:
            return None

        game.rating = data.rating

        await self.session.commit()
        await self.session.refresh(game)

        return game
