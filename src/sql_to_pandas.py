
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
    ]

    # Create Histogram
    plt.figure(figsize=(12, 6))

    plt.hist(
        movie_df["duration_int"].dropna(),
        bins=30,
        edgecolor="black"
    )

    plt.title("Distribution of Netflix Movie Duration")
    plt.xlabel("Duration (Minutes)")
    plt.ylabel("Number of Movies")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        PROJECT_ROOT / "images" / "movie_duration_histogram.png"
    )

    plt.show()












if __name__ == "__main__":
    load_data()
