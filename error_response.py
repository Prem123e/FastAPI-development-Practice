from fastapi import FastAPI, Body, Path, HTTPException, Request, status
from fastapi.responses import JSONResponse,Response
app=FastAPI()
employees = [
    {"id": 1, "name": "Rahul Sharma", "email": "rahul.sharma@example.com", "age": 28, "department": "IT", "designation": "Software Engineer", "salary": 65000, "is_active": True},
    {"id": 2, "name": "Priya Reddy", "email": "priya.reddy@example.com", "age": 32, "department": "HR", "designation": "HR Manager", "salary": 85000, "is_active": True},
    {"id": 3, "name": "Amit Verma", "email": "amit.verma@example.com", "age": 26, "department": "IT", "designation": "Python Developer", "salary": 55000, "is_active": True},
    {"id": 4, "name": "Sneha Patel", "email": "sneha.patel@example.com", "age": 29, "department": "Finance", "designation": "Financial Analyst", "salary": 70000, "is_active": False},
    {"id": 5, "name": "Arjun Kumar", "email": "arjun.kumar@example.com", "age": 35, "department": "Marketing", "designation": "Marketing Lead", "salary": 95000, "is_active": True},
    {"id": 6, "name": "Kavya Nair", "email": "kavya.nair@example.com", "age": 27, "department": "IT", "designation": "Backend Developer", "salary": 60000, "is_active": True},
    {"id": 7, "name": "Vikram Singh", "email": "vikram.singh@example.com", "age": 31, "department": "Sales", "designation": "Sales Executive", "salary": 58000, "is_active": True},
    {"id": 8, "name": "Ananya Rao", "email": "ananya.rao@example.com", "age": 30, "department": "Finance", "designation": "Accountant", "salary": 72000, "is_active": False},
    {"id": 9, "name": "Kiran Das", "email": "kiran.das@example.com", "age": 25, "department": "IT", "designation": "Junior Developer", "salary": 40000, "is_active": True},
    {"id": 10, "name": "Meera Iyer", "email": "meera.iyer@example.com", "age": 34, "department": "HR", "designation": "HR Executive", "salary": 68000, "is_active": True}
]
from pydantic import BaseModel

def create_error_response(
        status_code:int,
        error_code:str,
        message:str,
        path:str
):
    return JSONResponse(
        status_code=status_code,
        content={
            "succes":False,
            "error_code":error_code,
            "message":message,
            "path":path
        }
    )
@app.exception_handler(HTTPException)
def http_exception_handler(request:Request,exc:HTTPException):
    return create_error_response(
        status_code=exc.status_code,
        error_code="Employee already exists",
        message=exc.detail,
        path=request.url.path
    )
