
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

        
    

    # Filter release years 2015-2021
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

    # Create visualization
    yearly_type.plot(
        kind="line",
        figsize=(12, 6),
        marker="o"
    )

    plt.title("Netflix Content by Release Year (2015-2021)")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.legend(title="Content Type")
    plt.xticks(range(2015, 2022))
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        PROJECT_ROOT / "images" / "netflix_yearly_2015_2021.png"
    )

    plt.show()










if __name__ == "__main__":
    load_data()
