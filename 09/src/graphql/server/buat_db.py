import sqlite3

conn = sqlite3.connect("graphql/server/departemen-sdm.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sdm (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    npp TEXT NOT NULL,
    nama TEXT NOT NULL
)
""")

data = [
    (1, "112233", "Karyawan 1"),
    (2, "223344", "Karyawan 2"),
    (3, "334455", "Karyawan 3"),
]

cursor.executemany("INSERT OR IGNORE INTO sdm (id, npp, nama) VALUES (?, ?, ?)", data)
conn.commit()
conn.close()
print("Berhasil membuat departemen-sdm.db!")
