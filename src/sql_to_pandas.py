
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

        
    

    
    # Filter years
    filtered_df = df[
        df["release_year"].between(2015, 2021)
    ]

    # Group by year and type
    yearly_type = (
        filtered_df
        .groupby(["release_year", "type"])
        .size()
        .unstack(fill_value=0)
    )

    # Create Bar Chart
    yearly_type.plot(
        kind="bar",
        figsize=(12, 6),
        width=0.8
    )

    plt.title("Netflix Movies vs TV Shows (2015-2021)")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.legend(title="Content Type")
    plt.xticks(rotation=0)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        PROJECT_ROOT / "images" / "netflix_bar_chart.png"
    )

    plt.show()











if __name__ == "__main__":
    load_data()
