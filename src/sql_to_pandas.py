
import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "processed" / "netflix.db"



def load_data():
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM netflix_titles",
        conn
    )

    conn.close()

    # Group data by type
    result = df.groupby("type").size()

    print("Total Content by Type:")
    print(result)

    # Group data by release_year
    yearly = df.groupby("release_year").size()

    print("\nTotal Content by Year:")
    print(yearly.sort_values(ascending=False).head(10))

    # Group by release_year and type
    yearly_type = df.groupby(
        ["release_year", "type"]
    ).size().reset_index(name="total")

    print("\nYearly Content by Type:")
    print(yearly_type.head(20))


if __name__ == "__main__":
    load_data()


if __name__ == "__main__":
    load_data()
