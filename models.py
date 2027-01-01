from sqlalchemy import Boolean, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class UsuarioDB(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[int] = mapped_column(String(50), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    cafes: Mapped[list["CafeDB"]] = relationship(back_populates="creador")


class CafeDB(Base):
    __tablename__ = "cafes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(100))
    precio: Mapped[float] = mapped_column(Float)
    disponible: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    creador: Mapped[UsuarioDB | None] = relationship(back_populates="cafes")
