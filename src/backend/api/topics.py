from fastapi import APIRouter, HTTPException
from sqlmodel import delete, select
from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import MCQ, SubTopics, Topics
from pydantic import BaseModel


class TopicCreate(BaseModel):
    topic_name: str
    topic_code: str
    subject_id: int


class TopicRead(BaseModel):
    id: int
    topic_name: str
    topic_code: str


router = APIRouter(tags=["Topic"])


@router.get("/topic", response_model=list[TopicRead])
async def get_topics(session: SessionDep):
    statement = select(Topics)
    results = session.exec(statement).all()
    return results


@router.post("/topic")
async def add_topic(topic: TopicCreate, session: SessionDep, _: CurrentUser):
    db_topic = Topics.model_validate(topic)
    session.add(db_topic)
    session.commit()
    session.refresh(db_topic)
    return db_topic


@router.delete("/topic/{topic_code}")
async def delete_topic(topic_code: str, session: SessionDep, _: CurrentUser):
    topic = session.exec(
        select(Topics).where(Topics.topic_code == topic_code)
    ).first()
    if topic is None:
        raise HTTPException(
            status_code=404, detail=f"Topic with code {topic_code} not found"
        )

    subtopics = session.exec(
        select(SubTopics.id).where(SubTopics.topic_id == topic.id)
    ).all()
    if subtopics:
        session.exec(delete(MCQ).where(MCQ.subtopic_id.in_(subtopics)))
        session.exec(delete(SubTopics).where(SubTopics.id.in_(subtopics)))

    session.delete(topic)
    session.commit()

    return {
        "message": f"Deleted topic '{topic_code}'",
        "topic_code": topic_code,
        "deleted_subtopics": len(subtopics),
    }
