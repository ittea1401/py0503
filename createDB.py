
import sqlite3

# اتصال به دیتابیس
conn = sqlite3.connect("Shop.db")

# فعال سازی کلیدهای خارجی
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

# ساخت جدول مشتریان
cursor.execute("""
                    CREATE TABLE IF NOT EXISTS Customers (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        phone TEXT,
                        photo TEXT
                    )
                    """)

# ساخت جدول محصولات
cursor.execute("""
                CREATE TABLE IF NOT EXISTS Products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL DEFAULT 0
                )
                """)

# ساخت جدول فاکتورها
cursor.execute("""
CREATE TABLE IF NOT EXISTS Factors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cid INTEGER NOT NULL,
    date TEXT NOT NULL,
    total REAL DEFAULT 0,

    FOREIGN KEY (cid)
        REFERENCES Customers(id)
)
""")

# ساخت جدول جزئیات فاکتور
cursor.execute("""
CREATE TABLE IF NOT EXISTS Factor_Details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fid INTEGER NOT NULL,
    pid INTEGER NOT NULL,
    no INTEGER NOT NULL,
    price REAL NOT NULL,
    total REAL NOT NULL,

    FOREIGN KEY (fid)
        REFERENCES factors(id),

    FOREIGN KEY (pid)
        REFERENCES Products(id)
)
""")

conn.commit()
conn.close()

print("Database created successfully!")
