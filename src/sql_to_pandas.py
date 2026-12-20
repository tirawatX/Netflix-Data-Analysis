
import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "processed" / "netflix.db"


def load_data():
    conn = sqlite3.connect(DB_PATH)

    query = """
        SELECT
            type,
            COUNT(*) AS total
        FROM netflix_titles
        GROUP BY type
        ORDER BY total DESC;
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    print("Netflix Content Summary:")
    print(df)

    print("\nTotal Records:")
    print(df["total"].sum())

    print("\nDataFrame Shape:")
    print(df.shape)


if __name__ == "__main__":
    load_data()
