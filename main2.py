from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector


app=FastAPI()

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="practise"
)

@app.get("/")
def greet():
    return{"welcome student"}

class Student(BaseModel):
    name:str
    college:str
    email:EmailStr


@app.post("/insert-student")
def insert_student(s:Student):

    cursor=connection.cursor()

    query="""INSERT INTO Students (name,college,email) VALUES (%s,%s,%s)"""
    values=(s.name,s.college,s.email)

    cursor.execute(query,values)
    connection.commit()

    return {"message": "Data inserted successfully"}

@app.get("/display-students")
def display_students():

    cursor=connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Students")
    students=cursor.fetchall()
    cursor.close()

    return students

@app.get("/display-one-student/{student_id}")
def display_one_student(student_id:int):

    cursor=connection.cursor(dictionary=True)
    cursor.execute("select * from students where id=%s",(student_id,))
    student=cursor.fetchone()
    cursor.close()

    if student is None:
        return {"error": "Student not found"}
    return student