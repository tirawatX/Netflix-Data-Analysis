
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

    # Filter Movie released from 2020 onwards
    filtered_df = df[
        (df["type"] == "Movie") &
        (df["release_year"] >= 2020)
    ]

    print("Filtered Movies:")
    print(filtered_df[["title", "release_year", "type"]].head(10))

    print("\nTotal Movies:")
    print(len(filtered_df))

    print("\nYear Distribution:")
    print(filtered_df["release_year"].value_counts().sort_index())


if __name__ == "__main__":
    load_data()
