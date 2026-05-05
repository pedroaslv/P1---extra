# Projeto com PostgreSQL, Docker e Alembic

Esse projeto cria um banco de dados de produtos usando PostgreSQL no Docker.

## Tabela

A tabela criada foi `products`, com:

- `id`
- `name`
- `price`
- `quantity`

## Como rodar

```bash
docker compose up --build
```

## Como entrar no banco

```bash
docker exec -it products_db psql -U products_user -d products_db
```

## Testes

Ver as tabelas:

```sql
\dt
```

Ver os produtos:

```sql
SELECT * FROM products;
```

Inserir um produto:

```sql
INSERT INTO products (name, price, quantity)
VALUES ('Mouse', 89.90, 15);
```

## Migration

A migration está na pasta `alembic/versions`.
