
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

    
    
    # Analyze missing values
    missing = df.isnull().sum()

    print("\nMissing Values:")
    print(missing[missing > 0])

    # Calculate missing percentage
    missing_percent = (df.isnull().mean() * 100).round(2)

    print("\nMissing Percentage:")
    print(missing_percent[missing_percent > 0])

    # Total missing cells
    print("\nTotal Missing Cells:")
    print(df.isnull().sum().sum())






if __name__ == "__main__":
    load_data()
