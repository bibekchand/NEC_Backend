from fastapi import APIRouter, HTTPException
from ..deps import CurrentUser
from ..core.db_config import SessionDep
from ..helper import delete_mock_test_questions
from ..models.tables import MockTest, Syllabus, MockTestQuestions
from pydantic import BaseModel
from sqlmodel import select

router = APIRouter(tags=["Mock"])


class MockTestCreate(BaseModel):
    name: str | None = None
    syllabus_code: str


class MockTestQuestionCreate(BaseModel):
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    answer: str
    explanation: str | None = None
    mock_test_id: int


class MockTestQuestionRead(BaseModel):
    id: int
    question: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    answer: str
    explanation: str | None = None


class MockTestRead(BaseModel):
    name: str
    id: int


@router.post("/mock")
async def add_mock_test(mock_test: MockTestCreate, session: SessionDep, _: CurrentUser):
    statement = select(Syllabus).where(
        Syllabus.syllabus_code == mock_test.syllabus_code
    )
    syllabus_id = session.exec(statement).one_or_none().id
    db_mock_test = MockTest(name=mock_test.name, syllabus_id=syllabus_id)
    session.add(db_mock_test)
    session.commit()
    session.refresh(db_mock_test)
    return {"message": "Successfully added mock test object", "data": db_mock_test}


@router.get("/mock", response_model=list[MockTestRead])
async def get_mock_test(syllabus_code: str, session: SessionDep):
    statement = select(Syllabus).where(Syllabus.syllabus_code == syllabus_code)
    syllabus_id = session.exec(statement).first().id
    statement = select(MockTest).where(MockTest.syllabus_id == syllabus_id)
    mock_tests = session.exec(statement).all()
    return mock_tests


@router.post("/mock/questions")
async def add_questions_to_mock_object(
    questions: list[MockTestQuestionCreate], session: SessionDep, _: CurrentUser
):
    for question in questions:
        db_questions = MockTestQuestions.model_validate(question)
        session.add(db_questions)
    session.commit()
    return {"message": "Successfully added questions to the mock test"}


@router.get("/mock/questions")
async def get_mock_test_questions_by_id(mock_test_id: int, session: SessionDep):
    statement = select(MockTestQuestions).where(
        MockTestQuestions.mock_test_id == mock_test_id
    )
    db_questions = session.exec(statement).all()
    print(db_questions)
    return db_questions


@router.delete("/mock/questions")
async def delete_mock_test_question_by_id(mock_test_id: int, session: SessionDep):
    statement = select(MockTest).where(MockTest.id == mock_test_id)
    mock_test = session.exec(statement).first()
    if mock_test is None:
        raise HTTPException(
            status_code=404, detail="A mock test with the given id doesn't exist"
        )
    number = delete_mock_test_questions(session, mock_test_id)
    session.delete(mock_test)
    session.commit()
    return {"Message": f"Successfully removed {number} questions and also the f{mock_test.name} having id {mock_test.id} ✅"}
