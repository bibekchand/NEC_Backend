from fastapi import APIRouter, HTTPException
from sqlmodel import delete, select
from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import MCQ, SubTopics, Topics
from pydantic import BaseModel


class SubTopicCreate(BaseModel):
    subtopic_code: str
    subtopic_name: str
    topic_id: int


class SubTopicRead(BaseModel):
    id: int
    subtopic_code: str
    subtopic_name: str
    topic_id: int


class SubTopicWithTopicRead(SubTopicRead):
    topic_name: str


router = APIRouter(tags=["SubTopic"])


@router.get("/subtopic", response_model=list[SubTopicRead])
async def get_subtopics(session: SessionDep):
    statement = select(SubTopics)
    results = session.exec(statement).all()
    return results


@router.get("/subtopic/topic/{topic_id}", response_model=list[SubTopicWithTopicRead])
async def get_subtopics_by_topic(topic_id: int, session: SessionDep):
    statement = (
        select(SubTopics, Topics.topic_name)
        .join(Topics, SubTopics.topic_id == Topics.id)
        .where(SubTopics.topic_id == topic_id)
    )
    results = session.exec(statement).all()
    return [
        SubTopicWithTopicRead(
            id=subtopic.id,
            subtopic_code=subtopic.subtopic_code,
            subtopic_name=subtopic.subtopic_name,
            topic_id=subtopic.topic_id,
            topic_name=topic_name,
        )
        for subtopic, topic_name in results
    ]


@router.get(
    "/subtopic/topic-code/{topic_code}",
    response_model=list[SubTopicWithTopicRead],
)
async def get_subtopics_by_topic_code(topic_code: str, session: SessionDep):
    topic = session.exec(select(Topics).where(Topics.topic_code == topic_code)).first()
    if topic is None:
        raise HTTPException(status_code=404, detail=f"Topic with code {topic_code} not found")

    statement = (
        select(SubTopics, Topics.topic_name)
        .join(Topics, SubTopics.topic_id == Topics.id)
        .where(SubTopics.topic_id == topic.id)
    )
    results = session.exec(statement).all()
    return [
        SubTopicWithTopicRead(
            id=subtopic.id,
            subtopic_code=subtopic.subtopic_code,
            subtopic_name=subtopic.subtopic_name,
            topic_id=subtopic.topic_id,
            topic_name=topic_name,
        )
        for subtopic, topic_name in results
    ]


@router.post("/subtopic")
async def add_subtopic(subtopic: SubTopicCreate, session: SessionDep, _: CurrentUser):
    db_subtopic = SubTopics.model_validate(subtopic)
    session.add(db_subtopic)
    session.commit()
    session.refresh(db_subtopic)
    return db_subtopic


@router.delete("/subtopic/{subtopic_code}")
async def delete_subtopic(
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

    mcqs = session.exec(
        select(MCQ.id).where(MCQ.subtopic_id == subtopic.id)
    ).all()
    if mcqs:
        session.exec(delete(MCQ).where(MCQ.subtopic_id == subtopic.id))

    session.delete(subtopic)
    session.commit()

    return {
        "message": f"Deleted subtopic '{subtopic_code}'",
        "subtopic_code": subtopic_code,
        "deleted_mcqs": len(mcqs),
    }
