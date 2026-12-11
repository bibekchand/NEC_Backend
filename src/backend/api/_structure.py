from sqlmodel import Session, delete, select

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
