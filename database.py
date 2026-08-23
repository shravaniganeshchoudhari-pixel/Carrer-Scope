import sqlite3
from pathlib import Path

DB_PATH = Path("database/careerscope.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            education TEXT,
            career_goal TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assessments (
            assessment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            skill TEXT NOT NULL,
            current_level INTEGER,
            required_level INTEGER,
            gap INTEGER,
            FOREIGN KEY (student_id) REFERENCES students(student_id)
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, education, career_goal):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, education, career_goal)
        VALUES (?, ?, ?)
    """, (name, education, career_goal))

    student_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return student_id


def add_assessment(
    student_id,
    skill,
    current_level,
    required_level
):
    gap = max(required_level - current_level, 0)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO assessments
        (student_id, skill, current_level, required_level, gap)
        VALUES (?, ?, ?, ?, ?)
    """, (
        student_id,
        skill,
        current_level,
        required_level,
        gap
    ))

    conn.commit()
    conn.close()


def get_student_assessments(student_id):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT skill, current_level, required_level, gap
        FROM assessments
        WHERE student_id = ?
    """, (student_id,))

    data = cursor.fetchall()

    conn.close()

    return data


if __name__ == "__main__":
    create_tables()
    print("CareerScope database initialized successfully!")