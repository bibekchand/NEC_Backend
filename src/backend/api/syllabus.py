from fastapi import APIRouter, HTTPException
from sqlmodel import select
from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import Syllabus, Subjects, SyllabusSubject
from pydantic import BaseModel

from sqlmodel import Session, delete

from ..models.tables import MCQ, SubTopics, Topics


def delete_subject_structure(session: Session, subject_id: int) -> int:
    """Delete all topics, subtopics, and MCQs under a subject.

    Returns the number of topics that were removed.
    """
    topic_ids = session.exec(
        select(Topics.id).where(Topics.subject_id == subject_id)
    ).all()
    if not topic_ids:
        return 0

    subtopic_ids = session.exec(
        select(SubTopics.id).where(SubTopics.topic_id.in_(topic_ids))
    ).all()
    if subtopic_ids:
        session.exec(delete(MCQ).where(MCQ.subtopic_id.in_(subtopic_ids)))
    session.exec(delete(SubTopics).where(SubTopics.topic_id.in_(topic_ids)))
    session.exec(delete(Topics).where(Topics.id.in_(topic_ids)))
    return len(topic_ids)


class SyllabusCreate(BaseModel):
    syllabus_name: str
    syllabus_code: str
    pdf_link: str | None = None


class SyllabusRead(BaseModel):
    id: int
    syllabus_name: str
    syllabus_code: str
    pdf_link: str | None = None


class SubTopicRead(BaseModel):
    id: int
    subtopic_code: str
    subtopic_name: str
    topic_id: int


class TopicWithSubTopicsRead(BaseModel):
    id: int
    topic_code: str
    topic_name: str
    subject_id: int
    subtopics: list[SubTopicRead]


class SubjectWithTopicsRead(BaseModel):
    id: int
    subject_code: str
    subject_name: str
    syllabus_id: int
    topics: list[TopicWithSubTopicsRead]


router = APIRouter(tags=["Syllabus"])


@router.get("/syllabus", response_model=list[SyllabusRead])
async def get_syllabus(session: SessionDep):
    statement = select(Syllabus)
    results = session.exec(statement).all()
    return results


@router.get("/syllabus/{syllabus_code}/subjects", response_model=list[SubjectWithTopicsRead])
async def get_subjects_and_topics_by_syllabus(
    syllabus_code: str, session: SessionDep
):
    syllabus = session.exec(
        select(Syllabus).where(Syllabus.syllabus_code == syllabus_code)
    ).first()
    if syllabus is None:
        raise HTTPException(
            status_code=404, detail=f"Syllabus with code {syllabus_code} not found"
        )

    statement = (
        select(Subjects, SyllabusSubject, Topics, SubTopics)
        .join(SyllabusSubject, SyllabusSubject.subject_id == Subjects.id)
        .where(SyllabusSubject.syllabus_id == syllabus.id)
        .outerjoin(Topics, Topics.subject_id == Subjects.id)
        .outerjoin(SubTopics, SubTopics.topic_id == Topics.id)
        .order_by(Subjects.id, Topics.id, SubTopics.id)
    )
    results = session.exec(statement).all()

    subjects: dict[int, SubjectWithTopicsRead] = {}
    topics: dict[int, TopicWithSubTopicsRead] = {}

    for subject, _link, topic, subtopic in results:
        if subject.id not in subjects:
            subjects[subject.id] = SubjectWithTopicsRead(
                id=subject.id,
                subject_code=subject.subject_code,
                subject_name=subject.subject_name,
                syllabus_id=syllabus.id,
                topics=[],
            )

        if topic is None:
            continue

        if topic.id not in topics:
            topic_read = TopicWithSubTopicsRead(
                id=topic.id,
                topic_code=topic.topic_code,
                topic_name=topic.topic_name,
                subject_id=topic.subject_id,
                subtopics=[],
            )
            topics[topic.id] = topic_read
            subjects[subject.id].topics.append(topic_read)

        if subtopic is not None:
            topics[topic.id].subtopics.append(
                SubTopicRead(
                    id=subtopic.id,
                    subtopic_code=subtopic.subtopic_code,
                    subtopic_name=subtopic.subtopic_name,
                    topic_id=subtopic.topic_id,
                )
            )

    return list(subjects.values())


@router.post("/syllabus")
async def add_syllabus(
    syllabus: SyllabusCreate, session: SessionDep, _: CurrentUser
):
    db_syllabus = Syllabus(
        syllabus_name=syllabus.syllabus_name,
        syllabus_code=syllabus.syllabus_code,
        pdf_link=syllabus.pdf_link,
    )
    session.add(db_syllabus)
    session.commit()
    session.refresh(db_syllabus)
    return db_syllabus


@router.patch("/syllabus/{syllabus_code}/pdf-link")
async def set_syllabus_pdf_link(syllabus_code: str, pdf_link: str, session: SessionDep):
    syllabus = session.exec(
        select(Syllabus).where(Syllabus.syllabus_code == syllabus_code)
    ).first()
    if syllabus is None:
        raise HTTPException(
            status_code=404, detail=f"Syllabus {syllabus_code} not found"
        )

    syllabus.pdf_link = pdf_link
    session.add(syllabus)
    session.commit()
    session.refresh(syllabus)
    return syllabus


@router.get("/syllabus/{syllabus_code}/pdf-link", response_model=dict[str, str])
async def get_syllabus_pdf_link(syllabus_code: str, session: SessionDep):
    syllabus = session.exec(
        select(Syllabus).where(Syllabus.syllabus_code == syllabus_code)
    ).first()
    if syllabus is None:
        raise HTTPException(
            status_code=404, detail=f"Syllabus {syllabus_code} not found"
        )
    if not syllabus.pdf_link:
        raise HTTPException(
            status_code=404, detail=f"No PDF link found for syllabus {syllabus_code}"
        )
    return {"syllabus_code": syllabus_code, "pdf_link": syllabus.pdf_link}


@router.delete("/syllabus/{syllabus_code}")
async def delete_syllabus(
    syllabus_code: str, session: SessionDep, _: CurrentUser
):
    syllabus = session.exec(
        select(Syllabus).where(Syllabus.syllabus_code == syllabus_code)
    ).first()
    if syllabus is None:
        raise HTTPException(
            status_code=404, detail=f"Syllabus {syllabus_code} not found"
        )

    links = session.exec(
        select(SyllabusSubject).where(
            SyllabusSubject.syllabus_id == syllabus.id)
    ).all()

    orphan_subject_ids: list[int] = []
    for link in links:
        other_links = session.exec(
            select(SyllabusSubject).where(
                SyllabusSubject.subject_id == link.subject_id,
                SyllabusSubject.syllabus_id != syllabus.id,
            )
        ).all()
        if not other_links:
            orphan_subject_ids.append(link.subject_id)

    session.delete(syllabus)

    deleted_subjects = 0
    for subject_id in orphan_subject_ids:
        subject = session.get(Subjects, subject_id)
        if subject is None:
            continue
        delete_subject_structure(session, subject.id)
        session.delete(subject)
        deleted_subjects += 1

    session.commit()

    return {
        "message": f"Deleted syllabus '{syllabus_code}'",
        "syllabus_code": syllabus_code,
        "deleted_subjects": deleted_subjects,
    }
