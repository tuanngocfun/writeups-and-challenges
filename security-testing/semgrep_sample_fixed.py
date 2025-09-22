import os, secrets, sqlite3, json, subprocess

# 1) Secrets: không hardcode, lấy từ ENV hoặc secret store
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

# 2) Command execution: không chuyền thẳng user input vào shell
cmd = input("Insert a command [date|whoami]: ").strip()
ALLOWED = {"date": ["date"], "whoami": ["whoami"]}
if cmd in ALLOWED:
    subprocess.run(ALLOWED[cmd], check=True)  # không dùng shell=True
else:
    print("Command not allowed")

# 3) Security token: dùng secrets thay random.*
token = secrets.token_urlsafe(16)
print(f"Token: {token}")

# 4) SQLi: luôn dùng parameterized query
conn = sqlite3.connect('example.db')
cur = conn.cursor()
username = input("Username: ")
cur.execute("SELECT * FROM users WHERE username = ?", (username,))
rows = cur.fetchall()
print(f"Fetched {len(rows)} rows")

# 5) Insecure deserialization: tránh pickle.loads cho dữ liệu không tin cậy
data = input("Enter JSON: ")
obj = json.loads(data)     # an toàn hơn pickle cho untrusted input
print("Parsed JSON keys:", list(obj) if isinstance(obj, dict) else type(obj).__name__)

