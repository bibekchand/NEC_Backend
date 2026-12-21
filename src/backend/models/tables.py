from datetime import UTC, datetime

from sqlalchemy import Column, DateTime
from sqlmodel import Field, Relationship, SQLModel


class SyllabusSubject(SQLModel, table=True):
    __tablename__ = "syllabus_subject"

    syllabus_id: int = Field(foreign_key="syllabus.id", primary_key=True)

    subject_id: int = Field(foreign_key="subjects.id", primary_key=True)


class Syllabus(SQLModel, table=True):
    __tablename__ = "syllabus"

    id: int = Field(default=None, primary_key=True)
    syllabus_code: str = Field(index=True, nullable=False)
    syllabus_name: str = Field(index=True, nullable=False)
    pdf_link: str | None = Field(default=None, nullable=True)
    subjects: list[Subjects] = Relationship(
        back_populates="syllabuses", link_model=SyllabusSubject
    )
    mock_tests: list[MockTest] = Relationship(back_populates="syllabus")


class Subjects(SQLModel, table=True):
    __tablename__ = "subjects"

    id: int = Field(default=None, primary_key=True)
    subject_code: str = Field(index=True, unique=True, nullable=False)
    subject_name: str = Field(index=True, nullable=False)
    syllabuses: list[Syllabus] = Relationship(
        back_populates="subjects", link_model=SyllabusSubject
    )


class Topics(SQLModel, table=True):
    __tablename__ = "topics"

    id: int = Field(default=None, primary_key=True)
    subject_id: int = Field(foreign_key="subjects.id", nullable=False)
    topic_code: str = Field(index=True, nullable=False)
    topic_name: str = Field(index=True, nullable=False)


class SubTopics(SQLModel, table=True):
    __tablename__ = "subtopics"

    id: int = Field(default=None, primary_key=True)
    topic_id: int = Field(foreign_key="topics.id", nullable=False)
    subtopic_code: str = Field(index=True, nullable=False)
    subtopic_name: str = Field(index=True, nullable=False)


class MCQ(SQLModel, table=True):
    __tablename__ = "mcq"

    id: int = Field(default=None, primary_key=True)
    subtopic_id: int = Field(foreign_key="subtopics.id", nullable=False)
    question: str = Field(index=True, nullable=False)
    option_a: str | None = Field(default=None)
    option_b: str | None = Field(default=None)
    option_c: str | None = Field(default=None)
    option_d: str | None = Field(default=None)
    answer: str = Field(index=True, nullable=False)
    explanation: str | None = Field(default=None)


class UserTable(SQLModel, table=True):
    __tablename__ = "users"

    username: str = Field(primary_key=True, index=True)
    password: str = Field(nullable=False)


class ContactMessage(SQLModel, table=True):
    __tablename__ = "contact_messages"

    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True, nullable=False, max_length=120)
    email: str = Field(index=True, nullable=False, max_length=255)
    message: str = Field(nullable=False)
    is_read: bool = Field(default=False, nullable=False, index=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column=Column(DateTime(timezone=True), nullable=False, index=True),
    )


class MockTest(SQLModel, table=True):
    __tablename__ = "mocktest"
    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True, default="Mock Test")
    syllabus_id: int = Field(foreign_key="syllabus.id")
    syllabus: Syllabus = Relationship(back_populates="mock_tests")
    questions: list[MockTestQuestions] = Relationship(back_populates="mock_test")


class MockTestQuestions(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    question: str = Field(index=True, nullable=False)
    option_a: str | None = Field(default=None)
    option_b: str | None = Field(default=None)
    option_c: str | None = Field(default=None)
    option_d: str | None = Field(default=None)
    answer: str = Field(index=True, nullable=False)
    explanation: str | None = Field(default=None)
    mock_test_id: int = Field(foreign_key="mocktest.id")
    mock_test: MockTest = Relationship(back_populates="questions")
