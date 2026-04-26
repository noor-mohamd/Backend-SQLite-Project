import sqlite3

# 1. Initialize Database
def init_db():
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    # Create a table to store users
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            job_title TEXT
        )
    """)
    connection.commit()
    connection.close()

# 2. Function to add a new user
def add_user(username, job_title):
    try:
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        cursor.execute("INSERT INTO users (username, job_title) VALUES (?, ?)", (username, job_title))
        connection.commit()
        connection.close()
        print(f"Success: User {username} added to the database.")
    except sqlite3.IntegrityError:
        print(f"Error: User {username} already exists.")

# 3. Function to search for a user
def search_user(username):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    cursor.execute("SELECT job_title FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    connection.close()
    
    if result:
        print(f"Result: {username} is a {result[0]}")
    else:
        print("Result: User not found in database.")

# 4. Main System Execution
if __name__ == "__main__":
    init_db()
    print("--- Backend System with SQLite ---")
    
    # Example usage
    action = input("Type 'add' to register or 'find' to search: ").lower()
    
    if action == "add":
        name = input("Enter name: ").lower()
        job = input("Enter job title: ")
        add_user(name, job)
    elif action == "find":
        name = input("Enter name to search: ").lower()
        search_user(name)
    else:
        print("Invalid action.")