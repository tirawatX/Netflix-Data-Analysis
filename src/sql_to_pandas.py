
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

    result = df.groupby("type").agg(
        total_titles=("show_id", "count"),
        avg_release_year=("release_year", "mean"),
        oldest_year=("release_year", "min"),
        newest_year=("release_year", "max")
    )

    print("Netflix Statistics:")
    print(result)

    print("\nMovie Statistics:")
    print(result.loc["Movie"])

    print("\nTV Show Statistics:")
    print(result.loc["TV Show"])




if __name__ == "__main__":
    load_data()
