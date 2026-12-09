from sqlmodel import Session, select
from ..core.dep import engine
from ..models.tables import Syllabus, Subjects, Topics


SYLLABUS_CODE = "AEiE"
SYLLABUS_NAME = "Electronics, Communication and Information Engineering"

CHAPTERS = [
    {
        "subject_code": "AExE01",
        "subject_name": "Concept of Basic Electrical and Electronics Engineering",
        "topics": [
            ("AExE0101", "Basic concept"),
            ("AExE0102", "Network theorems"),
            ("AExE0103", "Alternating current fundamentals"),
            ("AExE0104", "Semiconductor devices"),
            ("AExE0105", "Signal generator"),
            ("AExE0106", "Amplifiers"),
        ],
    },
    {
        "subject_code": "AExE02",
        "subject_name": "Digital Logic and Microprocessor",
        "topics": [
            ("AExE0201", "Digital logic"),
            ("AExE0202", "Combinational and arithmetic circuits"),
            ("AExE0203", "Sequential logic circuit"),
            ("AExE0204", "Microprocessor"),
            ("AExE0205", "Microprocessor system"),
            ("AExE0206", "Interrupt operations"),
        ],
    },
    {
        "subject_code": "ACtE03",
        "subject_name": "Programming Language and Its Applications",
        "topics": [
            ("ACtE0301", "Introduction to C programming"),
            ("ACtE0302", "Pointers, structure and data files in C programming"),
            ("ACtE0303", "C++ language constructs with objects and classes"),
            ("ACtE0304", "Features of object-oriented programming"),
            ("ACtE0305", "Pure virtual function and file handling"),
            ("ACtE0306", "Generic programming and exception handling"),
        ],
    },
    {
        "subject_code": "ACtE04",
        "subject_name": "Computer Organization and Embedded System",
        "topics": [
            ("ACtE0401", "Control and central processing units"),
            ("ACtE0402", "Computer arithmetic and memory system"),
            ("ACtE0403", "Input-Output organization and multiprocessor"),
            ("ACtE0404", "Hardware-Software design issues on embedded system"),
            ("ACtE0405", "Real-Time operating and control system"),
            ("ACtE0406", "Hardware description language and IC technology"),
        ],
    },
    {
        "subject_code": "ACtE05",
        "subject_name": "Concept of Computer Network and Network Security System",
        "topics": [
            ("ACtE0501", "Introduction to computer networks and physical layer"),
            ("ACtE0502", "Data link layer"),
            ("ACtE0503", "Network layer"),
            ("ACtE0504", "Transport layer"),
            ("ACtE0505", "Application layer"),
            ("ACtE0506", "Network security"),
        ],
    },
    {
        "subject_code": "AEiE06",
        "subject_name": "Electromagnetic and Communication System",
        "topics": [
            ("AEiE0601", "Electric field and Magnetic field"),
            ("AEiE0602", "Wave propagation and antenna"),
            ("AEiE0603", "Communication System"),
            ("AEiE0604", "Data communication and information theory"),
            ("AEiE0605", "Signal and system"),
            ("AEiE0606", "Digital Signal Processing"),
        ],
    },
    {
        "subject_code": "AEiE07",
        "subject_name": "Data Structures, Database and Operating System",
        "topics": [
            ("AEiE0701", "Data structure and algorithm"),
            ("AEiE0702", "Sorting, searching, and graphs"),
            ("AEiE0703", "Data modeling"),
            ("AEiE0704", "Transaction processing, concurrency control and crash recovery"),
            ("AEiE0705", "Operating System and process management"),
            ("AEiE0706", "Memory management, file systems and system administration"),
        ],
    },
    {
        "subject_code": "AEiE08",
        "subject_name": "Theory of Computation and Computer Graphics",
        "topics": [
            ("AEiE0801", "Finite automata"),
            ("AEiE0802", "Context free language"),
            ("AEiE0803", "Turing machine"),
            ("AEiE0804", "Computer graphics"),
            ("AEiE0805", "Two-dimensional transformation"),
            ("AEiE0806", "Three-dimensional transformation"),
        ],
    },
    {
        "subject_code": "AEiE09",
        "subject_name": "Telecommunication and Soft Switching",
        "topics": [
            ("AEiE0901", "Telecommunication and wireless communication"),
            ("AEiE0902", "Equalization and diversity techniques"),
            ("AEiE0903", "Switching systems and Traffic engineering"),
            ("AEiE0904", "Data communication switching techniques"),
            ("AEiE0905", "IP switching"),
            ("AEiE0906", "Soft switching"),
        ],
    },
    {
        "subject_code": "AALL10",
        "subject_name": "Project Planning, Design and Implementation",
        "topics": [
            ("AALL1001", "Engineering drawings and its concepts"),
            ("AALL1002", "Engineering Economics"),
            ("AALL1003", "Project planning and scheduling"),
            ("AALL1004", "Project management"),
            ("AALL1005", "Engineering professional practice"),
            ("AALL1006", "Engineering Regulatory Body"),
        ],
    },
]


def get_or_create(session, model, **filters):
    statement = select(model).where(
        *[getattr(model, key) == value for key, value in filters.items()]
    )
    instance = session.exec(statement).first()
    if instance is not None:
        return instance
    instance = model(**filters)
    session.add(instance)
    session.flush()
    return instance


def seed_topics():
    with Session(engine) as session:
        syllabus = get_or_create(
            session,
            Syllabus,
            syllabus_code=SYLLABUS_CODE,
            syllabus_name=SYLLABUS_NAME,
        )

        subject_count = 0
        topic_count = 0
        for chapter in CHAPTERS:
            subject = get_or_create(
                session,
                Subjects,
                syllabus_id=syllabus.id,
                subject_code=chapter["subject_code"],
                subject_name=chapter["subject_name"],
            )
            subject_count += 1

            for topic_code, topic_name in chapter["topics"]:
                get_or_create(
                    session,
                    Topics,
                    subject_id=subject.id,
                    topic_code=topic_code,
                    topic_name=topic_name,
                )
                topic_count += 1

        session.commit()

    print(f"Seeded syllabus {SYLLABUS_CODE}: {subject_count} subjects, {topic_count} topics")


if __name__ == "__main__":
    seed_topics()
