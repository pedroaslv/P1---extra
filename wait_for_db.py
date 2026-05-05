import time

from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

from database import DATABASE_URL


def wait_for_database() -> None:
    engine = create_engine(DATABASE_URL, future=True)

    for attempt in range(1, 21):
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            print("Banco pronto.")
            return
        except OperationalError:
            print(f"Aguardando banco... tentativa {attempt}/20")
            time.sleep(3)

    raise RuntimeError("Nao foi possivel conectar ao banco.")


if __name__ == "__main__":
    wait_for_database()
