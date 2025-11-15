from sqlmodel import create_engine, SQLModel, Session
import os

# Database URL - use PostgreSQL if DATABASE_URL is set, otherwise use SQLite
database_url = os.getenv("DATABASE_URL")
if database_url:
    # PostgreSQL connection
    # Convert postgresql:// to postgresql+psycopg2:// for SQLAlchemy
    if database_url.startswith("postgresql://"):
        database_url = database_url.replace("postgresql://", "postgresql+psycopg2://", 1)
    engine = create_engine(database_url, echo=True)
else:
    # SQLite fallback for local development
    sqlite_file_name = "database.db"
    sqlite_url = f"sqlite:///{sqlite_file_name}"
    engine = create_engine(sqlite_url, echo=True)


def create_db_and_tables():
    """Create database and tables"""
    # Import models to register them with SQLModel
    from models import Session, CalculatorLog
    SQLModel.metadata.create_all(engine)


def get_session():
    """Get database session"""
    with Session(engine) as session:
        yield session

