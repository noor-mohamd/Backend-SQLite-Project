# User Management System (Backend)
A professional Python-based backend application designed to handle user records efficiently using a relational database.



## Technical Stack
* **Language:** Python 3.x
* **Database:** SQLite3 (Relational Database)
* **Architecture:** Persistent Data Storage

## Core Functionalities
* **Data Persistence:** Unlike basic scripts, this system saves data to a physical `database.db` file.
* **User Registration:** Securely adds usernames and job titles to the SQL table.
* **Smart Search:** Fast retrieval of user information using indexed SQL queries.
* **Error Handling:** Built-in protection against duplicate entries (Integrity Checks).

## How it Works
1. The system initializes a local SQL database.
2. Users can interact via the terminal to input or find data.
3. Every transaction is committed to the disk to ensure no data loss.
