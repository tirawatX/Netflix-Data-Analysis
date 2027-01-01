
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

    # Create Scatter Plot
    plt.figure(figsize=(12, 6))

    plt.scatter(
        movie_df["release_year"],
        movie_df["duration_int"],
        alpha=0.4
    )

    plt.title("Movie Duration vs Release Year")
    plt.xlabel("Release Year")
    plt.ylabel("Duration (Minutes)")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        PROJECT_ROOT / "images" / "movie_scatter_plot.png"
    )

    plt.show()




if __name__ == "__main__":
    load_data()
