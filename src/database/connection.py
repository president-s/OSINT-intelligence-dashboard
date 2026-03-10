from sqlalchemy import create_engine
from src.config.settings import DATABASE_URL

def get_engine():
    """Create and return a SQLAlchemy engine connected to the database specified in the settings."""
    return create_engine(DATABASE_URL)

    