
import sqlite3
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "processed" / "netflix.db"




def load_data():
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM netflix_titles",
        conn
    )

    conn.close()

        
    
    # Select Movie only
    movie_df = df[
        (df["type"] == "Movie") &
        (df["duration_unit"] == "min")
    ].dropna(subset=["release_year", "duration_int"])

    # Calculate correlation
    correlation = movie_df[
        ["release_year", "duration_int"]
    ].corr()

    print("\nCorrelation Matrix:")
    print(correlation)

    # Get correlation between two columns
    result = movie_df["release_year"].corr(
        movie_df["duration_int"]
    )

    print("\nRelease Year vs Duration:")
    print(result)





if __name__ == "__main__":
    load_data()
