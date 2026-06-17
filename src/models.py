import sqlite3
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR,"data","weather.db")

def init_db():
    """initialise the weather database."""
    os.makedirs(os.path.join(BASE_DIR,"data"), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_data (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            city        TEXT    NOT NULL,
            country     TEXT    NOT NULL,
            timestamp   TEXT    NOT NULL,
            temperature REAL    NOT NULL,
            windspeed   REAL    NOT NULL,
            weathercode INTEGER NOT NULL,
            condition   TEXT    NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    print("databse has been initialisd")
def get_db():
    """Return a database connection."""
    return sqlite3.connect(DB_PATH)

if __name__ == "__main__":
    init_db()