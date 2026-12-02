# AI: SQL to ORM Refactoring and Security Analysis

## Objective
Use an AI assistant to refactor a procedural `mysql.connector` script (raw SQL) into a SQLAlchemy ORM version, and analyze the security and maintainability benefits.

## Files
- `initial_raw_sql.py` – original script using raw parameterized SQL.
- `refactored_orm.py` – SQLAlchemy ORM version with a declarative `User` model, table creation, and create/read/update/delete/list functions.

## What changed
- SQL strings replaced by a `User` class mapped to the `users` table.
- Table created from the model with `Base.metadata.create_all(engine)`.
- Operations go through a `Session`, with `commit()` and `rollback()` on errors.
- Uniqueness and non-null rules are declared once in the model.

## Why the ORM version is better
- **Security:** the ORM always binds values as parameters, so SQL injection is avoided by default rather than by developer discipline.
- **Maintainability:** schema lives in one model; changes are made once, and typos in attribute names fail early.
- **Portability:** changing the connection string (e.g. to SQLite or PostgreSQL) needs no query rewrites.
- **Transactions:** sessions handle commit/rollback cleanly.

## How to run
```bash
pip install sqlalchemy mysql-connector-python
python refactored_orm.py
```
Update the connection string in `refactored_orm.py` first.

## AI interaction
The prompt and a screenshot of the AI response are in the submitted Google Doc.
