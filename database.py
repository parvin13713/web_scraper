import sqlite3


DB_NAME = "data/news.db"


def create_database():
    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS news (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        category TEXT,
        source TEXT,
        link TEXT UNIQUE,
        date TEXT
    )
    """)

    connection.commit()
    connection.close()


def save_news(title, category, source, link, date):
    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO news (title, category, source, link, date)
    VALUES (?, ?, ?, ?, ?)
    """, (title, category, source, link, date))

    connection.commit()
    connection.close()

def get_news():
    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
    SELECT title, category, source, link, date
    FROM news
    ORDER BY id DESC
    """)

    news = cursor.fetchall()

    connection.close()

    return news
