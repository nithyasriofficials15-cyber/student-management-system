# Student Management System
# Nithya Sri S - VJINIX-2026-855533

import sqlite3

# Database connect
conn = sqlite3.connect('students.db')
cursor = conn.cursor()

# Table create
cursor.execute('''CREATE TABLE IF NOT EXISTS students
             (id TEXT PRIMARY KEY, name TEXT, dept TEXT, email TEXT)''')

def add_student(sid, name, dept, email):
    cursor.execute("INSERT INTO students VALUES (?,?,?,?)", (sid, name, dept, email))
    conn.commit()
    print(f"Added {name}")

# Example data
add_student("VJINIX-855533", "Nithya Sri S", "CSE", "nithya@example.com")

print("Student Management System Ready - Coimbatore")
