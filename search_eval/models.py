"""Data model.

Tables arrive with the features that need them. Types should stay SQLAlchemy's
generic ones, so the same model runs on Postgres in production and on SQLite in
unit tests. Queries use the 2.0 style (`select()`, `text()`) on SQLAlchemy 1.4,
which is what adsmutils pins, so a move to 2.x is a version bump.
"""

from sqlalchemy.orm import declarative_base

# Alembic autogenerates migrations from this metadata (alembic/env.py).
Base = declarative_base()
