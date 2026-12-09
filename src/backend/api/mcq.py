from fastapi import APIRouter
from sqlmodel import select
from ..core.dep import SessionDep
from ..models.tables import MCQ
from pydantic import BaseModel


class MCQCreate(BaseModel):
    subtopic_id: int
    question: str
    option_a: str | None = None
    option_b: str | None = None
    option_c: str | None = None
    option_d: str | None = None
    answer: str
    explanation: str | None = None


class MCQBulkCreate(BaseModel):
    mcqs: list[MCQCreate]


class MCQRead(BaseModel):
    id: int
    subtopic_id: int
    question: str
    option_a: str | None = None
    option_b: str | None = None
    option_c: str | None = None
    option_d: str | None = None
    answer: str
    explanation: str | None = None


router = APIRouter(tags=["MCQ"])


@router.get("/mcq", response_model=list[MCQRead])
async def get_mcqs(session: SessionDep):
    statement = select(MCQ)
    results = session.exec(statement).all()
    return results


@router.post("/mcq")
async def add_mcq(mcq: MCQCreate, session: SessionDep):
    db_mcq = MCQ.model_validate(mcq)
    session.add(db_mcq)
    session.commit()
    session.refresh(db_mcq)
    return db_mcq


@router.post("/mcq/bulk", response_model=list[MCQRead])
async def add_bulk_mcqs(mcqs: MCQBulkCreate, session: SessionDep):
    db_mcqs = [MCQ.model_validate(mcq) for mcq in mcqs.mcqs]
    session.add_all(db_mcqs)
    session.commit()
    for db_mcq in db_mcqs:
        session.refresh(db_mcq)
    return db_mcqs
