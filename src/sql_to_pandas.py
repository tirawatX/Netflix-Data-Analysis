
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

    
    # Count titles by country
    country_counts = (
        df["country"]
        .dropna()
        .str.split(", ")
        .explode()
        .value_counts()
    )

    # Sort descending and get top 10
    top_countries = country_counts.head(10)

    print("\nTop 10 Countries:")
    print(top_countries)





if __name__ == "__main__":
    load_data()
