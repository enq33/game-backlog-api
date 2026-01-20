from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    platform: Mapped[str] = mapped_column(nullable=True)
    genre: Mapped[str] = mapped_column(nullable=True)
    hours: Mapped[int] = mapped_column(nullable=False, default=0)
    is_finished: Mapped[bool] = mapped_column(default=False, nullable=False)
    rating: Mapped[int] = mapped_column(nullable=True)
