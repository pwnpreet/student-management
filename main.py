from fastapi import FastAPI
import mysql.connector

app= FastAPI()

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="pwn2003",
        database="student_db"
    )

@app.get("/")
def home():
    return {"message": "backend is working"}

@app.post("/add_student")
def add_student(name:str, email:str, course: str, semester:int):
    conn= get_db_connection()
    cursor= conn.cursor()

    query= "INSERT INTO students(name, email, course, semester) VALUES (%s, %s, %s, %s)"
    values= (name, email, course, semester)

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "student added successfully"}

# get students
@app.get("/students")
def get_students():
    conn= get_db_connection()
    cursor= conn.cursor()

    cursor.execute("SELECT * FROM students")
    data= cursor.fetchall()

    cursor.close()
    conn.close()

    return {"students": data}
