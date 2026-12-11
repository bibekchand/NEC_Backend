from fastapi import APIRouter
from sqlmodel import select
from ..core.db_config import SessionDep
from ..models.tables import Disciplines
from pydantic import BaseModel


class DisciplineCreate(BaseModel):
    name: str
    discipline_code: str


router = APIRouter(tags=["Discipline"])


@router.get("/disciplines")
async def get_disciplines(session: SessionDep):
    disciplines = session.exec(select(Disciplines)).all()
    print("discipline=>", disciplines)
    return disciplines


@router.post("/disciplines")
async def add_discipline(discipline: DisciplineCreate, session: SessionDep):
    db_discipline = Disciplines.model_validate(discipline)
    session.add(db_discipline)
    session.commit()
    session.refresh(db_discipline)
    return discipline
