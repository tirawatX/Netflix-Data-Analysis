import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "processed" / "netflix.db"


def load_data():
    conn = sqlite3.connect(DB_PATH)

    query = """
        SELECT *
        FROM netflix_titles
        LIMIT 10;
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    print("DataFrame:")
    print(df)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)


if __name__ == "__main__":
  load_data()
