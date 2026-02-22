import csv
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional

app = FastAPI()

# 1. Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

# 2. Load the data using the built-in CSV module
# This guarantees that 'studentId' is correctly formatted as an Integer
students_data = []
try:
    with open("q-fastapi.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students_data.append({
                "studentId": int(row["studentId"]), # Strictly convert to integer
                "class": row["class"]
            })
except FileNotFoundError:
    print("Error: 'q-fastapi.csv' not found.")

# 3. Define the /api endpoint
@app.get("/api")
def get_students(classes: Optional[List[str]] = Query(None, alias="class")):
    """
    Returns student data wrapped in a dictionary under the 'students' key.
    Supports multiple 'class' query params: /api?class=1A&class=1B
    """
    # If no 'class' parameter is provided, return all students
    if not classes:
        return {"students": students_data}
    
    # Filter: Return student if their class is in the requested list
    filtered = [
        s for s in students_data 
        if s["class"] in classes
    ]
    
    # Returning an OBJECT with the "students" key to fix the Type Mismatch
    return {"students": filtered}
