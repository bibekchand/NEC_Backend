from typing import Annotated
from sqlmodel import create_engine, Session, SQLModel, text
from fastapi import Depends
from .settings import get_settings
settings = get_settings()

engine = create_engine(settings.db_url, echo=True)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


with engine.connect() as conn:
    print(conn.execute(
        text("SELECT current_database(), current_schema()")
    ).fetchone())

    print(conn.execute(
        text("SELECT to_regclass('public.syllabus')")
    ).fetchone())
