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

cursor=connection.cursor()

@app.get("/")
def greet():
    return{"welcome student"}

class Student(BaseModel):
    name:str
    college:str
    email:EmailStr


@app.post("/student")
def greet_student(s:Student):

    query="""INSERT INTO Students (name,college,email) VALUES (%s,%s,%s)"""
    values=(s.name,s.college,s.email)

    cursor.execute(query,values)
    connection.commit()

    return {"message": "Data inserted successfully"}
    