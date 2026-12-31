from sqlalchemy import Boolean, Float, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class CafeDB(Base):
    __tablename__ = "cafes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(100))
    precio: Mapped[float] = mapped_column(Float)
    disponible: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")


class UsuarioDB(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
