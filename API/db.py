import sqlite3
import os

# Database file path
DB_PATH = 'clinic.db'

# Initialize database
def init_db():
    """Create database tables from models.sql"""
    if os.path.exists(DB_PATH):
        return  # Database already exists

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Read and execute SQL file
    with open('models.sql', 'r') as f:
        sql_script = f.read()
        cursor.executescript(sql_script)

    conn.commit()
    conn.close()
    print("Database initialized successfully!")

# Get database connection
def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn

# Query helper functions
def execute_query(query, params=(), fetch_one=False):
    """Execute a query and return results"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(query, params)

    if fetch_one:
        result = cursor.fetchone()
    else:
        result = cursor.fetchall()

    conn.close()
    return result

def execute_update(query, params=()):
    """Execute an insert/update/delete query"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id
