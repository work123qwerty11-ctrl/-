from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import BigInteger, String, Numeric, DateTime, ForeignKey, JSON

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True)
    username: Mapped[str | None] = mapped_column(String(128), nullable=True)
    balance: Mapped[float] = mapped_column(Numeric(18, 2), default=1000)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class GameRound(Base):
    __tablename__ = "game_rounds"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    game: Mapped[str] = mapped_column(String(32))
    wager: Mapped[float] = mapped_column(Numeric(18, 2))
    payout: Mapped[float] = mapped_column(Numeric(18, 2), default=0)
    result: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
