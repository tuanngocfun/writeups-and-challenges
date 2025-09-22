import os, random, sqlite3, pickle

DB_PASSWORD = "supersecretpassword"

user_input = input("Insert a command: ")
os.system(user_input)

token = random.randint(100000, 999999)
print(f"Token: {token}")

conn = sqlite3.connect('example.db')
cur = conn.cursor()
username = input("Username: ")
query = f"SELECT * FROM users WHERE username = '{username}'"
cur.execute(query)

unused_variable = 42

data = input("Enter serialised data: ")
pickle.loads(data)

