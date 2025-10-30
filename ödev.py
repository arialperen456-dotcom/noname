import sqlite3

conn = sqlite3.connect('ödev.db')
cursor = conn.cursor()

# Eski tabloyu sil
cursor.execute("DROP TABLE IF EXISTS projects")

# Yeni tabloyu oluştur
cursor.execute("""
CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    name TEXT,
    description TEXT,
    skills TEXT,
    screenshot TEXT
)
""")

# Örnek veriler ekle
cursor.execute("INSERT INTO projects (name, description, skills, screenshot) VALUES (?, ?, ?, ?)",
               ("Proje 1", "Bu benim ilk projem", "Python, Flask", "https://example.com/screenshot1.png"))
cursor.execute("INSERT INTO projects (name, description, skills, screenshot) VALUES (?, ?, ?, ?)",
               ("Proje 2", "Bu ikinci projem", "HTML, CSS, JS", "https://example.com/screenshot2.png"))

conn.commit()
conn.close()

print("Yeni tablo oluşturuldu ve veriler eklendi ✅")