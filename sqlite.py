import sqlite3
connection = sqlite3.connect('mydatabase.db')
cursor = connection.cursor()
#USERS TABLE 
cursor.execute("""
CREATE TABLE IF NOT EXISTS mood_logs(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               phone_number TEXT
)
""")
#CONTACTS TABLE 
cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               user_id INTEGER,
               contact_name TEXT,
               contact_phone_number TEXT
)
""")    
#TRIPS TABLE 
cursor.execute("""
CREATE TABLE IF NOT EXISTS trips(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               user_id INTEGER,
               start_location TEXT,
               destination TEXT,
               status TEXT,
               start_time TEXT,
               arrival_time TEXT
)
""")
connection.commit()
connection.close()
print("Database and tables created successfully!")
