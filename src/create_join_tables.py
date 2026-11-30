
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "processed" / "netflix.db"


def create_tables():
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    # สร้างตารางทดลอง
    cursor.execute("""
        DROP TABLE IF EXISTS netflix_sample
    """)

    cursor.execute("""
        CREATE TABLE netflix_sample (
            show_id TEXT PRIMARY KEY,
            note TEXT
        )
    """)

    # นำ show_id จาก Netflix มาใส่ในตารางทดลอง 5 รายการ
    cursor.execute("""
        INSERT INTO netflix_sample (show_id, note)
        SELECT show_id, 'Practice data'
        FROM netflix_titles
        LIMIT 5
    """)

    cursor.execute("""
        INSERT INTO netflix_sample (show_id, note)
        VALUES ('TEST99999', 'No matching title')
    """)

    conn.commit()
    conn.close()

    print("JOIN practice table created!")


if __name__ == "__main__":
    create_tables()
