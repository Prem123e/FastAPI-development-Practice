from fastapi import FastAPI, Body, Path, HTTPException, status
app=FastAPI()
#GET
@app.get("/")
def home():
    return {
        "message":"Hello Prem"
    }
@app.get("/employee")
def get_employees():
    return[
        {
        "id":100,
        "name":"Prem",
        "position":"QA"
        },
        {
            "id":101,
            "name":"Virat",
            "position":"Cricketer"
        }
    ]
#POST
@app.post("/employees")
def create_employee():
    return {
        "message":"Create employee"
    }
#PUT
@app.put("/employees")
def update_employee():
    return{
        "message":"Update employee"
    }
employees = [
    {
        "id": 1,
        "name": "Rahul",
        "age": 25,
        "department": "IT",
        "salary": 45000
    },
    {
        "id": 2,
        "name": "Priya",
        "age": 28,
        "department": "HR",
        "salary": 50000
    },
    {
        "id": 3,
        "name": "Arjun",
        "age": 30,
        "department": "Finance",
        "salary": 60000
    }
]

#PATH-PARA
@app.get("/employee/{employee_id}")
def get_employee(employee_id:int):
    for eachemp in employees:
        if eachemp['id']== employee_id:
            return eachemp
    return {"message":f"employeee of {employee_id} not found"}
#Post-single-employee
@app.post("/employee")
def add_employee(employee:dict=Body(...)):
    employees.append(employee)
    return{
        "message":"Employee added successfully",
        "employee":employee
    }
@app.get("/employee/restricted/{employee_id}")
def get_restricted_employee(employee_id:int=Path(
    ge=0,le=4,
    description="Employee Id must be in 1 to 3"
)):
    for employee in employees:
        if employee['id']==employee_id:
            return {
                "employee":employee
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Employee {employee_id} not found"
    )