"""Import all models so Alembic sees metadata."""
from sqlmodel import SQLModel

import app.models  # noqa: F401

__all__ = ["SQLModel"]
