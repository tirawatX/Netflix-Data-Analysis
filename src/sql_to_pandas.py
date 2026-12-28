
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

        
    

    # Group by release year and type
    yearly_type = (
        df.groupby(["release_year", "type"])
        .size()
        .unstack(fill_value=0)
    )

    # Plot
    yearly_type.plot(
        kind="line",
        figsize=(12, 6),
        marker="o"
    )

    plt.title("Netflix Content by Release Year")
    plt.xlabel("Release Year")
    plt.ylabel("Number of Titles")
    plt.legend(title="Content Type")
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(PROJECT_ROOT / "images" / "netflix_yearly_trend.png")
    plt.show()









if __name__ == "__main__":
    load_data()
