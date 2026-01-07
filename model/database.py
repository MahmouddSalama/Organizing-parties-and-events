import sqlite3
from datetime import datetime, timedelta

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect('events.db',check_same_thread=False)  
cursor = conn.cursor()

# Create a table to store events
cursor.execute('''
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    date TEXT NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL
)
''')
conn.commit()

# Function to insert an event into the database
def insert_event(name, date, start_time, end_time):
    cursor.execute('''
    INSERT INTO events (name, date, start_time, end_time)
    VALUES (?, ?, ?, ?)
    ''', (name, date, start_time, end_time))
    conn.commit()
    print(f"Event '{name}' added to the database.")
    
    
def fetch_events_on_date(date):
    cursor.execute('''
    SELECT * FROM events WHERE date = ?
    ''', (date,))
    return cursor.fetchall()

