from fastapi import APIRouter
from sqlmodel import select
from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import Topics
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
