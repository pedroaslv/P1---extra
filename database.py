import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://products_user:products_password@db:5432/products_db",
)


# Conexao com o banco.
engine = create_engine(DATABASE_URL, future=True)

# Sessao usada para executar comandos no banco.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


class Base(DeclarativeBase):
    pass
