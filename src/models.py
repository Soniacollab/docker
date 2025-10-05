from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer

class Base(DeclarativeBase):
    pass

class Game(Base):
    __tablename__ = "games"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[str] = mapped_column(String(1000), nullable=False)
    image: Mapped[str] = mapped_column(String(1024), nullable=True)  # URL
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    players: Mapped[str] = mapped_column(String(32), nullable=False)  # ex: "2-4"
    duration: Mapped[int] = mapped_column(Integer, nullable=False)    # minutes
