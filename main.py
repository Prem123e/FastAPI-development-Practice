from fastapi import FastAPI

app=FastAPI()
@app.get("/")
def home():
    return {
        "message":"Hello Prem"
    }
@app.get("/employee")
def get_employee():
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
@app.post("/employees")
def create_employee():
    return {
        "message":"Create employee"
    }
@app.put("/employees")
def update_employee():
    return{
        "message":"Update employee"
    }