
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

    
    
    
        
    # Create a copy
    df_filled = df.copy()

    # Calculate median by type
    median_by_type = df_filled.groupby("type")["duration_int"].median()

    print("\nMedian by Type:")
    print(median_by_type)

    # Fill missing values separately by type
    df_filled["duration_int"] = (
        df_filled.groupby("type")["duration_int"]
        .transform(lambda x: x.fillna(x.median()))
    )

    print("\nMissing After Filling:")
    print(df_filled.groupby("type")["duration_int"].apply(
        lambda x: x.isnull().sum()
    ))

    print("\nOriginal Missing:")
    print(df["duration_int"].isnull().sum())








if __name__ == "__main__":
    load_data()
