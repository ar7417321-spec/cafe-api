import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

URL_BASE_DATOS = os.getenv("DATABASE_URL", "sqlite:///./cafe.db")

# Render y Railway a veces entregan la URL empezando con "postgres://",
# pero SQLAlchemy 2.0 exige "postgresql+psycopg://"
if URL_BASE_DATOS.startswith("postgres://"):
    URL_BASE_DATOS = URL_BASE_DATOS.replace("postgres://", "postgresql+psycopg://", 1)
elif URL_BASE_DATOS.startswith("postgresql://"):
    URL_BASE_DATOS = URL_BASE_DATOS.replace("postgresql://", "postgresql+psycopg://", 1)

connect_args = {"check_same_thread": False} if URL_BASE_DATOS.startswith("sqlite") else {}

engine = create_engine(URL_BASE_DATOS, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


# Dependencia que abre y cierra la conexión en cada petición
def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
