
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

    
    
    
    # Check duration_int before filling
    print("\nBefore Filling:")
    print("Missing:", df["duration_int"].isnull().sum())

    # Calculate median
    median_duration = df["duration_int"].median()

    print("\nMedian Duration:", median_duration)

    # Create a copy
    df_filled = df.copy()

    # Fill missing values
    df_filled["duration_int"] = (
        df_filled["duration_int"].fillna(median_duration)
    )

    print("\nAfter Filling:")
    print("Missing:", df_filled["duration_int"].isnull().sum())

    print("\nOriginal Data:")
    print("Missing:", df["duration_int"].isnull().sum())







if __name__ == "__main__":
    load_data()
