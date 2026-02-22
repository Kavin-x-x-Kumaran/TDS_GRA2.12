import pandas as pd
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional

# Load the data into a list of dictionaries immediately
df = pd.read_csv("q-fastapi.csv")
# This creates a list like: [{"studentId": 1, "class": "1A"}, ...]
students_data = df.to_dict(orient="records")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Allows all origins
    allow_credentials=True,
    allow_methods=["GET"],    # We only need to allow GET requests
    allow_headers=["*"],      # Allows all headers
)

@app.get("/api")
def get_students(student_class: Optional[List[str]] = Query(None, alias="class")):
    # If no class is specified, return all students
    if not student_class:
        return {"students": students_data}
    
    # Filter students who belong to any of the classes in the list
    filtered_students = [
        s for s in students_data 
        if str(s["class"]) in student_class
    ]
    
    return {"students": filtered_students}