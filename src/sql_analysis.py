
import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_ROOT / "data" / "processed" / "netflix.db"


def run_query(query):
    conn = sqlite3.connect(DB_PATH)

    try:
        result = conn.execute(query).fetchall()
        return result
    finally:
        conn.close()


def main():

    # Query 1: Select all data
    print("\n========== QUERY 1 ==========")

    query = """
    SELECT *
    FROM netflix_titles
    LIMIT 5;
    """

    result = run_query(query)

    for row in result:
        print(row)


    # Query 2: Filter Movies
    print("\n========== QUERY 2 ==========")

    query = """
    SELECT title, type, release_year
    FROM netflix_titles
    WHERE type = 'Movie'
    LIMIT 10;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 3 ==========")
    
    query = """
    SELECT title, release_year
    FROM netflix_titles
    WHERE release_year = 2020
    LIMIT 10;
    """
    
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 4 ==========")
        
    query = """
    SELECT title ,type, release_year
    FROM netflix_titles
    WHERE type = 'TV Show'
    LIMIT 15;
    """
        
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 5 ==========")
            
    query = """
    SELECT title, type, release_year
    FROM netflix_titles
    WHERE release_year >= 2015
    ORDER BY release_year DESC
    LIMIT 10
    ;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 6 ==========")
                
    query = """
    SELECT title, type, release_year
    FROM netflix_titles
    WHERE release_year == 2020 AND type = 'Movie'
    LIMIT 10;
    """
        
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 7 ==========")
                    
    query = """
    SELECT title, type, release_year
    FROM netflix_titles
    WHERE release_year < 2015 AND type = 'TV Show'
    LIMIT 10;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 8 ==========")
                        
    query = """
    SELECT title, type, release_year
    FROM netflix_titles
    WHERE release_year <= 2020 AND release_year >= 2010
    LIMIT 10;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 9 ==========")
                            
    query = """
    SELECT title, type, release_year
    FROM netflix_titles
    ORDER BY release_year DESC
    LIMIT 20;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 10 ==========")
                                
    query = """
    SELECT COUNT(*)
    FROM netflix_titles
    WHERE type = 'Movie'
    ;
    """
        
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 11 ==========")
                                    
    query = """
    SELECT COUNT(*)
    FROM netflix_titles
    WHERE type = 'TV Show'
    ;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 12 ==========")
                                        
    query = """
    SELECT MIN(release_year)
    FROM netflix_titles
    ;
    """
        
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 13 ==========")
                                            
    query = """
    SELECT MAX(release_year)
    FROM netflix_titles
    ;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 14 ==========")
                                                
    query = """
    SELECT AVG(release_year)
    FROM netflix_titles
    ;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 15 ==========")
                                                    
    query = """
    SELECT
        type,
        COUNT(*) AS total
    FROM netflix_titles
    GROUP BY type;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 16 ==========")
                                                        
    query = """
    SELECT release_year, COUNT(*) AS total
    FROM netflix_titles
    GROUP BY release_year
    ORDER BY total DESC;
    """
        
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 17 ==========")
                                                            
    query = """
    SELECT type,release_year, COUNT(*) AS total
    FROM netflix_titles
    GROUP BY  release_year, type
    ORDER BY release_year DESC;
    """
        
    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 18 ==========")
                                                            
    query = """
    SELECT
        release_year,
        COUNT(*) AS total
    FROM netflix_titles
    GROUP BY release_year
    HAVING COUNT(*) > 200
    ORDER BY total DESC;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 19 ==========")
                                                                
    query = """
    SELECT
        type,
        COUNT(*) AS total
    FROM netflix_titles
    GROUP BY type
    HAVING COUNT(*) > 2000
    ORDER BY total DESC;
    """
        
    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 20 ==========")

    query = """
    SELECT
        netflix_titles.show_id,
        netflix_titles.title,
        netflix_titles.type,
        netflix_sample.note
    FROM netflix_titles
    INNER JOIN netflix_sample
        ON netflix_titles.show_id = netflix_sample.show_id;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 21 ==========")
    
    query = """
    SELECT
        n.show_id,
        n.title,
        n.type,
        s.note
    FROM netflix_titles AS n
    LEFT JOIN netflix_sample AS s
        ON n.show_id = s.show_id
    LIMIT 10;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 22 ==========")
    
    query = """
    SELECT
        COUNT(*) AS total_titles,
        COUNT(s.show_id) AS matched_titles
    FROM netflix_titles AS n
    LEFT JOIN netflix_sample AS s
        ON n.show_id = s.show_id
    ;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 23 ==========")
        
    query = """
    SELECT
        n.show_id,
        n.title,
        n.type,
        s.note
    FROM netflix_titles AS n
    LEFT JOIN netflix_sample AS s
        ON n.show_id = s.show_id
    WHERE s.show_id IS NULL;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 24 ==========")
            
    query = """
    SELECT
        n.show_id,
        n.title,
        s.note
    FROM netflix_titles AS n
    RIGHT JOIN netflix_sample AS s
        ON n.show_id = s.show_id;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 25 ==========")

    query = """
    SELECT
        n.show_id,
        n.title,
        s.show_id AS sample_id,
        s.note
    FROM netflix_titles AS n
    FULL OUTER JOIN netflix_sample AS s
        ON n.show_id = s.show_id;
    """

    result = run_query(query)

    print("Total rows:", len(result))
    print("First 5 rows:")

    for row in result[:5]:
        print(row)

    print("\n========== QUERY 26 ==========")

    query = """
    SELECT
        n.show_id,
        n.title,
        s.note
    FROM netflix_titles AS n
    RIGHT JOIN netflix_sample AS s
        ON n.show_id = s.show_id;
    """

    result = run_query(query)

    print("Total rows:", len(result))

    for row in result:
        print(row)


    print("\n========== QUERY 27 ==========")
                        
    query = """
    SELECT
        n.show_id,
        n.title,
        s.show_id AS sample_id,
        s.note
    FROM netflix_titles AS n
    FULL OUTER JOIN netflix_sample AS s
        ON n.show_id = s.show_id;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 28 ==========")
                            
    query = """
    SELECT
        COUNT(*) AS total_rows,
        COUNT(n.show_id) AS netflix_matched,
        COUNT(s.show_id) AS sample_matched
    FROM netflix_titles AS n
    FULL OUTER JOIN netflix_sample AS s
        ON n.show_id = s.show_id;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 29 ==========")

    query = """
    SELECT
        title,
        release_year
    FROM netflix_titles
    WHERE release_year > (
        SELECT AVG(release_year)
        FROM netflix_titles
    )
    ORDER BY release_year DESC
    LIMIT 10;
    """

    result = run_query(query)

    for row in result:
        print(row)

    print("\n========== QUERY 30 ==========")
    
    query = """
    SELECT
        title,
        duration_int
    FROM netflix_titles
    WHERE type = 'Movie'
        AND duration_unit = 'min'
        AND duration_int > (
            SELECT AVG(duration_int)
            FROM netflix_titles
            WHERE type = 'Movie'
                AND duration_unit = 'min'
        )
    ORDER BY duration_int DESC
    LIMIT 10;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 31 ==========")
        
    query = """
    SELECT title, country
    FROM netflix_titles
    WHERE country != 'Unknown'
        AND country IN (
            SELECT country
            FROM netflix_titles
            WHERE title = 'Squid Game'
                AND country != 'Unknown'
        )
    LIMIT 20;
    """

    result = run_query(query)

    print("Total rows:", len(result))

    for row in result:
        print(row)


    print("\n========== QUERY 32 ==========")
            
    query = """
    SELECT
        n.title,
        n.type,
        n.country
    FROM netflix_titles AS n
    WHERE n.type = 'TV Show'
        AND n.country != 'Unknown'
        AND EXISTS (
            SELECT 1
            FROM netflix_titles AS s
            WHERE s.type = 'Movie'
                AND s.country = n.country
        )
    LIMIT 20;
    """

    result = run_query(query)

    print("Total rows:", len(result))

    for row in result:
        print(row)


    print("\n========== QUERY 33 ==========")

    query = """
    SELECT
        title,
        duration_int,
        CASE
            WHEN duration_int < 60 THEN 'Short'
            WHEN duration_int <= 120 THEN 'Medium'
            ELSE 'Long'
        END AS duration_category
    FROM netflix_titles
    WHERE type = 'Movie'
        AND duration_unit = 'min'
    LIMIT 20;
    """

    result = run_query(query)

    for row in result:
        print(row)



    print("\n========== QUERY 34 ==========")
    
    query = """
    SELECT
        title,
        duration_int,
        CASE
            WHEN duration_int < 60 THEN 'Short'
            WHEN duration_int < 90 THEN 'Medium'
            WHEN duration_int < 120 THEN 'Long'
            ELSE 'Very Long'
        END AS duration_category
    FROM netflix_titles
    WHERE type = 'Movie'
        AND duration_unit = 'min'
    LIMIT 20;
    """

    result = run_query(query)

    for row in result:
        print(row)



    print("\n========== QUERY 35 ==========")
        
    query = """
    SELECT
        CASE
            WHEN duration_int < 60 THEN 'Short'
            WHEN duration_int < 90 THEN 'Medium'
            WHEN duration_int < 120 THEN 'Long'
            ELSE 'Very Long'
        END AS duration_category,
        COUNT(*) AS total_movies,
        AVG(duration_int) AS avg_duration
    FROM netflix_titles
    WHERE type = 'Movie'
        AND duration_unit = 'min'
    GROUP BY duration_category
    ORDER BY total_movies DESC;
    """

    result = run_query(query)

    for row in result:
        print(row)



    print("\n========== QUERY 36 ==========")
            
    query = """
    SELECT
        title,
        release_year,
        COUNT(*) OVER(
            PARTITION BY release_year
        ) AS total_by_year
    FROM netflix_titles
    ORDER BY release_year DESC
    LIMIT 20;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 37 ==========")
                
    query = """
    
    SELECT
        release_year,
        COUNT(*) AS total_titles,

        ROW_NUMBER() OVER(
            ORDER BY COUNT(*) DESC
        ) AS row_num,

        RANK() OVER(
            ORDER BY COUNT(*) DESC
        ) AS ranking,

        DENSE_RANK() OVER(
            ORDER BY COUNT(*) DESC
        ) AS dense_ranking

    FROM netflix_titles

    GROUP BY release_year

    ORDER BY total_titles DESC

    LIMIT 20;

    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 38 ==========")
                    
    query = """
    WITH movie_yearly_stats AS (
        SELECT
            release_year,
            COUNT(*) AS total_titles
        FROM netflix_titles
        WHERE type = 'Movie'
        GROUP BY release_year
    )

    SELECT *
    FROM movie_yearly_stats
    WHERE total_titles > 300
    ORDER BY total_titles DESC;

    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 39 ==========")
                        
    query = """
    WITH movie_stats AS (
        SELECT 
            release_year,
            COUNT(*) AS total_movies
        FROM netflix_titles
        WHERE type = 'Movie'
        GROUP BY release_year
    ),
    tv_stats AS (
        SELECT 
            release_year,
            COUNT(*) AS total_tv_shows
        FROM netflix_titles
        WHERE type = 'TV Show'
        GROUP BY release_year
    )
    SELECT
        movie_stats.release_year,
        movie_stats.total_movies,
        tv_stats.total_tv_shows
    FROM movie_stats
    INNER JOIN tv_stats 
        ON movie_stats.release_year = tv_stats.release_year
    ORDER BY movie_stats.release_year DESC
    LIMIT 20;
    """

    result = run_query(query)

    for row in result:
        print(row)



    print("\n========== QUERY 40 ==========")
                            
    query = """
    SELECT 
        release_year,
        COUNT(*) AS total_titles,
        type
    FROM netflix_titles
    WHERE type = 'Movie'
    GROUP BY release_year, type

    UNION ALL

    SELECT 
        release_year,
        COUNT(*) AS total_titles,
        type
    FROM netflix_titles
    WHERE type = 'TV Show'
    GROUP BY release_year, type



    ORDER BY release_year DESC
    LIMIT 20;
    """

    result = run_query(query)

    for row in result:
        print(row)


    print("\n========== QUERY 41 ==========")
                                
    create_view_query = """
    CREATE VIEW IF NOT EXISTS movie_duration_stats AS
    SELECT
        release_year,
        type,
        COUNT(*) AS total_movies,
        AVG(duration_int) AS avg_duration
    FROM netflix_titles
    WHERE type = 'Movie' AND duration_unit = 'min'
    GROUP BY release_year, type;
    """

    select_query = """
    SELECT *
    FROM movie_duration_stats
    ORDER BY avg_duration DESC
    LIMIT 10;
    """

    # 1. สั่งสร้าง View ก่อน
    run_query(create_view_query)

    # 2. ค่อยดึงข้อมูลจาก View
    result = run_query(select_query)

    for row in result:
        print(row)


    print("\n========== QUERY 42 ==========")
                                    
    create_index = """
    CREATE INDEX IF NOT EXISTS idx_netflix_release_year
    ON netflix_titles(release_year);
    """
    run_query(create_index)

    # ขั้นที่ 2: ใช้ EXPLAIN QUERY PLAN ตรวจสอบ Query
    explain_query = """
    EXPLAIN QUERY PLAN
    SELECT *
    FROM netflix_titles
    WHERE release_year = 2020;
    """
    print("--- EXPLAIN QUERY PLAN ---")
    explain_result = run_query(explain_query)
    for row in explain_result:
        print(row)

    # ขั้นที่ 3: ตรวจสอบ Index ของตาราง netflix_titles
    check_index = "PRAGMA index_list('netflix_titles');"
    print("\n--- PRAGMA INDEX LIST ---")
    index_result = run_query(check_index)
    for row in index_result:
        print(row)



    def transaction_practice():
        conn = sqlite3.connect(DB_PATH)

        try:
            cursor = conn.cursor()

            cursor.execute("DROP TABLE IF EXISTS transaction_test")

            cursor.execute("""
                CREATE TABLE transaction_test (
                    id INTEGER PRIMARY KEY,
                    balance INTEGER
                )
            """)

            cursor.executemany(
                "INSERT INTO transaction_test (id, balance) VALUES (?, ?)",
                [(1, 5000), (2, 3000)]
            )

            conn.commit()

            # เริ่ม Transaction
            cursor.execute("BEGIN TRANSACTION")

            cursor.execute("""
                UPDATE transaction_test
                SET balance = balance - 1000
                WHERE id = 1
            """)

            cursor.execute("""
                UPDATE transaction_test
                SET balance = balance + 1000
                WHERE id = 2
            """)

            # ทดลองยกเลิก
            conn.rollback()

            result = cursor.execute("""
                SELECT * FROM transaction_test
            """).fetchall()

            print("After ROLLBACK:")
            for row in result:
                print(row)

        finally:
            conn.close()

    transaction_practice()



    def constraint_practice():
        conn = sqlite3.connect(DB_PATH)

        try:
            cursor = conn.cursor()

            cursor.execute("DROP TABLE IF EXISTS constraint_test")

            cursor.execute("""
                CREATE TABLE constraint_test (
                    id INTEGER PRIMARY KEY,
                    username TEXT NOT NULL UNIQUE,
                    age INTEGER CHECK (age >= 18),
                    status TEXT DEFAULT 'active'
                )
            """)

            # ข้อมูลที่ถูกต้อง
            cursor.execute("""
                INSERT INTO constraint_test (id, username, age)
                VALUES (1, 'tirawat', 20)
            """)

            conn.commit()

            print("Valid insert: SUCCESS")

            # ทดลองข้อมูลผิด: อายุ 17
            try:
                cursor.execute("""
                    INSERT INTO constraint_test (id, username, age)
                    VALUES (2, 'test_user', 17)
                """)
                conn.commit()
            except sqlite3.IntegrityError as e:
                conn.rollback()
                print("Invalid age:", e)

            # แสดงข้อมูลทั้งหมด
            result = cursor.execute("""
                SELECT * FROM constraint_test
            """).fetchall()

            print("Final data:")
            for row in result:
                print(row)

        finally:
            conn.close()


    constraint_practice()



    def foreign_key_practice():
        conn = sqlite3.connect(DB_PATH)

        try:
            cursor = conn.cursor()

            # เปิด Foreign Key
            cursor.execute("PRAGMA foreign_keys = ON")

            cursor.execute("DROP TABLE IF EXISTS orders_test")
            cursor.execute("DROP TABLE IF EXISTS customers_test")

            cursor.execute("""
                CREATE TABLE customers_test (
                    customer_id INTEGER PRIMARY KEY,
                    username TEXT NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE orders_test (
                    order_id INTEGER PRIMARY KEY,
                    customer_id INTEGER,
                    product TEXT,

                    FOREIGN KEY (customer_id)
                        REFERENCES customers_test(customer_id)
                )
            """)

            # เพิ่มลูกค้า
            cursor.execute("""
                INSERT INTO customers_test
                VALUES (1, 'tirawat')
            """)

            # เพิ่ม Order ที่มีลูกค้าจริง
            cursor.execute("""
                INSERT INTO orders_test
                VALUES (101, 1, 'Laptop')
            """)

            conn.commit()
            print("Valid order: SUCCESS")

            # ทดลองเพิ่ม Order ที่ไม่มีลูกค้าจริง
            try:
                cursor.execute("""
                    INSERT INTO orders_test
                    VALUES (102, 999, 'Mouse')
                """)
                conn.commit()

            except sqlite3.IntegrityError as e:
                conn.rollback()
                print("Invalid order:", e)

            result = cursor.execute("""
                SELECT * FROM orders_test
            """).fetchall()

            print("Final orders:")
            for row in result:
                print(row)

        finally:
            conn.close()

    foreign_key_practice()

if __name__ == "__main__":
    main()
