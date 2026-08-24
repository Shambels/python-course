import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

DB_PORT = os.getenv("DATABASE_URL")


conn = psycopg2.connect(
    host=DB_HOST,
    port=DB_PORT,
    dbname="steam",
    user=DB_USER,
    password=DB_PASSWORD
)

### How to open and close cursor and connection if not using "with:" block
# cur = conn.cursor()
# cur.close()
# conn.close()

# Create a cursor
with conn.cursor() as cur:

    game_id = 8

    # Execute SQL
    cur.execute(
        "SELECT * FROM games WHERE id = %s;",
        (game_id,)  # !!  Tuple, with one value, don't forget comma !! 
    )

    rows = cur.fetchall()

    for row in rows:
        print(row)




