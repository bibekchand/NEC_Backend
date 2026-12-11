from fastapi import APIRouter, HTTPException
from sqlmodel import select
from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import MCQ, SubTopics, Topics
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
async def add_mcq(mcq: MCQCreate, session: SessionDep, _: CurrentUser):
    db_mcq = MCQ.model_validate(mcq)
    session.add(db_mcq)
    session.commit()
    session.refresh(db_mcq)
    return db_mcq


@router.post("/mcq/bulk", response_model=list[MCQRead])
async def add_bulk_mcqs(mcqs: MCQBulkCreate, session: SessionDep, _: CurrentUser):
    db_mcqs = [MCQ.model_validate(mcq) for mcq in mcqs.mcqs]
    session.add_all(db_mcqs)
    session.commit()
    for db_mcq in db_mcqs:
        session.refresh(db_mcq)
    return db_mcqs


@router.get("/mcq/subtopic-code/{subtopic_code}", response_model=list[MCQRead])
async def get_mcqs_by_subtopic_code(subtopic_code: str, session: SessionDep):
    subtopic = session.exec(
        select(SubTopics).where(SubTopics.subtopic_code == subtopic_code)
    ).first()
    if subtopic is None:
        raise HTTPException(
            status_code=404,
            detail=f"SubTopic with code {subtopic_code} not found",
        )

    mcqs = session.exec(select(MCQ).where(
        MCQ.subtopic_id == subtopic.id)).all()
    return mcqs


@router.delete("/mcq/subtopic-code/{subtopic_code}")
async def delete_mcqs_by_subtopic_code(
    subtopic_code: str, session: SessionDep, _: CurrentUser
):
    subtopic = session.exec(
        select(SubTopics).where(SubTopics.subtopic_code == subtopic_code)
    ).first()
    if subtopic is None:
        raise HTTPException(
            status_code=404,
            detail=f"SubTopic with code {subtopic_code} not found",
        )

    mcqs = session.exec(select(MCQ).where(
        MCQ.subtopic_id == subtopic.id)).all()
    for mcq_item in mcqs:
        session.delete(mcq_item)
    session.commit()

    return {
        "message": f"Deleted {len(mcqs)} MCQ(s) for subtopic '{subtopic_code}'",
        "subtopic_code": subtopic_code,
        "deleted_count": len(mcqs),
    }


@router.delete("/mcq/topic-code/{topic_code}")
async def delete_mcqs_by_topic_code(
    topic_code: str, session: SessionDep, _: CurrentUser
):
    topic = session.exec(select(Topics).where(
        Topics.topic_code == topic_code)).first()
    if topic is None:
        raise HTTPException(
            status_code=404,
            detail=f"Topic with code {topic_code} not found",
        )

    subtopics = session.exec(
        select(SubTopics).where(SubTopics.topic_id == topic.id)
    ).all()
    subtopic_ids = [subtopic.id for subtopic in subtopics]

    if not subtopic_ids:
        return {
            "message": f"Deleted 0 MCQ(s) for topic '{topic_code}'",
            "topic_code": topic_code,
            "deleted_count": 0,
        }

    mcqs = session.exec(select(MCQ).where(
        MCQ.subtopic_id.in_(subtopic_ids))).all()
    for mcq_item in mcqs:
        session.delete(mcq_item)
    session.commit()

    return {
        "message": f"Deleted {len(mcqs)} MCQ(s) for topic '{topic_code}'",
        "topic_code": topic_code,
        "deleted_count": len(mcqs),
    }
