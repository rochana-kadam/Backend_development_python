from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app=FastAPI()

@app.get("/")
def greet():
    return {"message": "Welcome"}

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="practise",
)



class Student(BaseModel):
    name:str
    college:str
    email:EmailStr

@app.post("/insert-student")
def insert_student(s:Student):

    cursor=connection.cursor()

    query="""insert into Students (name,college,email) values (%s,%s,%s)"""

    values=(s.name,s.college,s.email)

    cursor.execute(query,values)
    connection.commit()

    return {"message":f"{s.name} inserted successfully"}


@app.get("/display-students")
def display_students():
    cursor=connection.cursor(dictionary=True)

    cursor.execute("select * from Students")
    students=cursor.fetchall()

    cursor.close()

    return students

@app.get("/display-student/{student_name}")
def display_student(student_name:str):

    cursor=connection.cursor(dictionary=True)

    cursor.execute("select * from Students where name=%s",(student_name,))
    student=cursor.fetchone()
    cursor.close()
    
    if student is None:
        return {"error": "Student not found"}
    return student