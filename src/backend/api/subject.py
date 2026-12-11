from fastapi import APIRouter, HTTPException
from sqlmodel import select
from sqlalchemy.exc import IntegrityError
from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import Syllabus, Subjects, SyllabusSubject, Topics, SubTopics, MCQ
from ._structure import delete_subject_structure
from pydantic import BaseModel


class SubjectCreate(BaseModel):
    subject_name: str
    subject_code: str
    syllabus_code: str


class SubjectRead(BaseModel):
    id: int
    subject_name: str
    subject_code: str


class MCQRead(BaseModel):
    id: int
    question: str
    option_a: str | None = None
    option_b: str | None = None
    option_c: str | None = None
    option_d: str | None = None
    answer: str
    explanation: str | None = None


class SubTopicWithMCQsRead(BaseModel):
    id: int
    subtopic_code: str
    subtopic_name: str
    topic_id: int
    mcqs: list[MCQRead]


class TopicWithSubTopicsRead(BaseModel):
    id: int
    topic_code: str
    topic_name: str
    subject_id: int
    subtopics: list[SubTopicWithMCQsRead]


class SubTopicRead(BaseModel):
    id: int
    subtopic_code: str
    subtopic_name: str
    topic_id: int


class TopicWithSubTopicsOnlyRead(BaseModel):
    id: int
    topic_code: str
    topic_name: str
    subject_id: int
    subtopics: list[SubTopicRead]


router = APIRouter(tags=["Subject"])


@router.get("/subject", response_model=list[SubjectRead])
async def get_subject(session: SessionDep):
    statement = select(Subjects)
    results = session.exec(statement).all()
    return results


@router.get("/subject/{subject_code}/topics", response_model=list[TopicWithSubTopicsRead])
async def get_topics_subtopics_and_mcqs_by_subject(subject_code: str, session: SessionDep):
    subject = session.exec(
        select(Subjects).where(Subjects.subject_code == subject_code)
    ).first()
    if subject is None:
        raise HTTPException(
            status_code=404, detail=f"Subject with code {subject_code} not found"
        )

    statement = (
        select(Topics, SubTopics, MCQ)
        .outerjoin(SubTopics, SubTopics.topic_id == Topics.id)
        .outerjoin(MCQ, MCQ.subtopic_id == SubTopics.id)
        .where(Topics.subject_id == subject.id)
        .order_by(Topics.id, SubTopics.id, MCQ.id)
    )
    results = session.exec(statement).all()

    topics: dict[int, TopicWithSubTopicsRead] = {}
    subtopics: dict[int, SubTopicWithMCQsRead] = {}

    for topic, subtopic, mcq in results:
        if topic.id not in topics:
            topics[topic.id] = TopicWithSubTopicsRead(
                id=topic.id,
                topic_code=topic.topic_code,
                topic_name=topic.topic_name,
                subject_id=topic.subject_id,
                subtopics=[],
            )

        if subtopic is None:
            continue

        if subtopic.id not in subtopics:
            subtopic_read = SubTopicWithMCQsRead(
                id=subtopic.id,
                subtopic_code=subtopic.subtopic_code,
                subtopic_name=subtopic.subtopic_name,
                topic_id=subtopic.topic_id,
                mcqs=[],
            )
            subtopics[subtopic.id] = subtopic_read
            topics[topic.id].subtopics.append(subtopic_read)

        if mcq is not None:
            subtopics[subtopic.id].mcqs.append(
                MCQRead(
                    id=mcq.id,
                    question=mcq.question,
                    option_a=mcq.option_a,
                    option_b=mcq.option_b,
                    option_c=mcq.option_c,
                    option_d=mcq.option_d,
                    answer=mcq.answer,
                    explanation=mcq.explanation,
                )
            )

    return list(topics.values())


@router.get(
    "/subject/{subject_code}/topics-subtopics",
    response_model=list[TopicWithSubTopicsOnlyRead],
)
async def get_topics_and_subtopics_by_subject(subject_code: str, session: SessionDep):
    subject = session.exec(
        select(Subjects).where(Subjects.subject_code == subject_code)
    ).first()
    if subject is None:
        raise HTTPException(
            status_code=404, detail=f"Subject with code {subject_code} not found"
        )

    statement = (
        select(Topics, SubTopics)
        .outerjoin(SubTopics, SubTopics.topic_id == Topics.id)
        .where(Topics.subject_id == subject.id)
        .order_by(Topics.id, SubTopics.id)
    )
    results = session.exec(statement).all()

    topics: dict[int, TopicWithSubTopicsOnlyRead] = {}

    for topic, subtopic in results:
        if topic.id not in topics:
            topics[topic.id] = TopicWithSubTopicsOnlyRead(
                id=topic.id,
                topic_code=topic.topic_code,
                topic_name=topic.topic_name,
                subject_id=topic.subject_id,
                subtopics=[],
            )

        if subtopic is None:
            continue

        topics[topic.id].subtopics.append(
            SubTopicRead(
                id=subtopic.id,
                subtopic_code=subtopic.subtopic_code,
                subtopic_name=subtopic.subtopic_name,
                topic_id=subtopic.topic_id,
            )
        )

    return list(topics.values())


@router.post("/subject")
async def add_subject(subject: SubjectCreate, session: SessionDep, _: CurrentUser):
    syllabus = session.exec(
        select(Syllabus).where(Syllabus.syllabus_code == subject.syllabus_code)
    ).first()
    if syllabus is None:
        raise HTTPException(
            status_code=404, detail=f"Syllabus {subject.syllabus_code} not found"
        )

    db_subject = Subjects(
        subject_name=subject.subject_name,
        subject_code=subject.subject_code,
    )
    session.add(db_subject)

    try:
        session.flush()  # assign id before creating the link row
        session.add(
            SyllabusSubject(syllabus_id=syllabus.id, subject_id=db_subject.id)
        )
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409,
            detail=f"Subject with code {subject.subject_code} already exists",
        )
    session.refresh(db_subject)
    return db_subject


@router.post("/syllabus/{syllabus_code}/subjects/{subject_code}")
async def add_subject_to_syllabus(
    syllabus_code: str, subject_code: str, session: SessionDep, _: CurrentUser
):
    syllabus = session.exec(
        select(Syllabus).where(Syllabus.syllabus_code == syllabus_code)
    ).first()
    if syllabus is None:
        raise HTTPException(
            status_code=404, detail=f"Syllabus {syllabus_code} not found"
        )

    subject = session.exec(
        select(Subjects).where(Subjects.subject_code == subject_code)
    ).first()
    if subject is None:
        raise HTTPException(
            status_code=404, detail=f"Subject {subject_code} not found"
        )

    existing = session.exec(
        select(SyllabusSubject).where(
            SyllabusSubject.syllabus_id == syllabus.id,
            SyllabusSubject.subject_id == subject.id,
        )
    ).first()
    if existing is None:
        session.add(
            SyllabusSubject(syllabus_id=syllabus.id, subject_id=subject.id)
        )
        session.commit()

    return {
        "syllabus_code": syllabus_code,
        "syllabus_id": syllabus.id,
        "subject_code": subject_code,
        "subject_id": subject.id,
        "linked": True,
        "created": existing is None,
    }


@router.delete("/subject/{subject_code}")
async def delete_subject(
    subject_code: str, session: SessionDep, _: CurrentUser
):
    subject = session.exec(
        select(Subjects).where(Subjects.subject_code == subject_code)
    ).first()
    if subject is None:
        raise HTTPException(
            status_code=404, detail=f"Subject with code {subject_code} not found"
        )

    deleted_topics = delete_subject_structure(session, subject.id)
    session.delete(subject)
    session.commit()

    return {
        "message": f"Deleted subject '{subject_code}'",
        "subject_code": subject_code,
        "deleted_topics": deleted_topics,
    }
