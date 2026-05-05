import sqlite3
import os

DB_NAME = 'database.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS captions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_name TEXT,
            emotion TEXT,
            background TEXT,
            location TEXT,
            keyword TEXT,
            caption TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def insert_caption(image_name, emotion, background, location, keyword, caption):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO captions (image_name, emotion, background, location, keyword, caption)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (image_name, emotion, background, location, keyword, caption))
    conn.commit()
    conn.close()
