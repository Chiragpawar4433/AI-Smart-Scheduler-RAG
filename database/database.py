import sqlite3

conn = sqlite3.connect("scheduler.db")
cursor = conn.cursor()

# tasks table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT,
    duration INTEGER,
    priority TEXT,
    energy_level TEXT
)
""")

# schedule table
cursor.execute("""
CREATE TABLE IF NOT EXISTS schedule (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT,
    start_time TEXT,
    end_time TEXT
)
""")

# user preferences
cursor.execute("""
CREATE TABLE IF NOT EXISTS user_preferences (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    work_start TEXT,
    work_end TEXT,
    peak_productivity TEXT
)
""")

conn.commit()
conn.close()