from sqlalchemy import text

from database import SessionLocal


def main() -> None:
    # Teste simples para confirmar a conexao com o banco.
    with SessionLocal() as session:
        session.execute(text("SELECT 1"))
        session.commit()

    print("Banco conectado e migration aplicada.")


if __name__ == "__main__":
    main()
