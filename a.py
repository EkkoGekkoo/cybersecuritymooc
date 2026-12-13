import sqlite3

with sqlite3.connect("working.sqlite3") as conn:
    with open("db.sql", "w", encoding="utf-8") as file:
        for line in conn.iterdump():
            file.write(line + "\n")
        file.close()
    file.close()


import sqlite3

conn = sqlite3.connect("working.sqlite3")
print(conn.execute("SELECT id, username FROM auth_user").fetchall())
conn.close()