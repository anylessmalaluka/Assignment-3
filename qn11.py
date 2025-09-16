An API (Application Programming Interface) allows applications to communicate with each other. In Python, we often use the requests library for web APIs.

GET request example:

import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
if response.status_code == 200:
    print(response.json())
else:
    print("Request failed!")


SQLite Connection Example:

import sqlite3

# Step 1: Connect (creates db if not exists)
connection = sqlite3.connect("mydatabase.db")

# Step 2: Create cursor
cursor = connection.cursor()

# Step 3: Create table
cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")

# Step 4: Insert data
cursor.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))

# Step 5: Commit changes
connection.commit()

# Step 6: Query data
cursor.execute("SELECT * FROM users")
print(cursor.fetchall())

# Step 7: Close connection
connection.close()