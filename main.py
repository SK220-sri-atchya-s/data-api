
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
from typing import List

app = FastAPI(title="Date API")

# JSON data model
class Record(BaseModel):
    id: int
    name: str
    amount: float
    date: date

# Sample data
records = [
    {
        "id": 1,
        "name": "Laptop",
        "amount": 55000,
        "date": "2026-12-01"
    },
    {
        "id": 2,
        "name": "Mobile",
        "amount": 25000,
        "date": "2026-12-02"
    }
]

# Home API
@app.get("/")
def home():
    return {"message": "Date API is running"}

# Get all records
@app.get("/records")
def get_records():
    return records

# Get records by date
@app.get("/records/date/{record_date}")
def get_records_by_date(record_date: date):
    result = [
        record for record in records
        if record["date"] == record_date.isoformat()
    ]
    return result

# Insert a new record
@app.post("/records")
def create_record(record: Record):
    records.append(record.model_dump(mode="json"))
    return {
        "message": "Record created successfully",
        "data": record
    }
