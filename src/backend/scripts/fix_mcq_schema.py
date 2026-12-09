from sqlalchemy import text
from ..core.dep import engine


STATEMENTS = [
    "ALTER TABLE mcq ADD COLUMN IF NOT EXISTS explanation VARCHAR",
    "ALTER TABLE mcq ALTER COLUMN option_a DROP NOT NULL",
    "ALTER TABLE mcq ALTER COLUMN option_b DROP NOT NULL",
    "ALTER TABLE mcq ALTER COLUMN option_c DROP NOT NULL",
    "ALTER TABLE mcq ALTER COLUMN option_d DROP NOT NULL",
]


def fix_mcq_schema():
    with engine.begin() as connection:
        for statement in STATEMENTS:
            connection.execute(text(statement))

    print("Aligned mcq table with MCQ model")


if __name__ == "__main__":
    fix_mcq_schema()
