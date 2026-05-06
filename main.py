from fastapi import FastAPI
import pandas as pd
from sqlalchemy import create_engine

app = FastAPI()

engine = create_engine("mysql+pymysql://root:@localhost/student_db")


@app.get("/")
def home():
    return {"message": "Student Performance API is Running"}


@app.get("/students")
def get_students():
    query = "SELECT * FROM exams LIMIT 10"
    df = pd.read_sql(query, engine)

    return df.to_dict(orient="records")