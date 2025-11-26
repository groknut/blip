
from pathlib import Path
import sqlite3

database_path = Path(__file__).parent / "database.db"
connect = sqlite3.connect(database_path, check_same_thread=False)
cursor = connect.cursor();

cursor.execute(
"""
CREATE TABLE IF NOT EXISTS `USERS`
(
    id INTEGER PRIMARY KEY NOT NULL UNIQUE,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    description TEXT NOT NULL
)
"""
)

cursor.execute(
"""
CREATE TABLE IF NOT EXISTS `POSTS`
(
    id INTEGER PRIMARY KEY NOT NULL UNIQUE,
    user_id INTEGER NOT NULL,
    text TEXT NOT NULL,
    likes INTEGER NOT NULL,
    FOREIGN KEY ('user_id') REFERENCES `USERS`(`id`)
)
"""
)

cursor.execute(
"""
CREATE TABLE IF NOT EXISTS `SETTINGS`
(
    id INTEGER PRIMARY KEY NOT NULL UNiQUE,
    user_id INTEGER NOT NULL UNIQUE,
    theme TEXT NOT NULL DEFAULT 'default',
    FOREIGN KEY ('user_id') REFERENCES `USERS`(`id`)
)
"""
)
