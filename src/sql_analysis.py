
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

    for row in result:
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


if __name__ == "__main__":
    main()
