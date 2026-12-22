
from fastapi import FastAPI, Body, Path, HTTPException, status
app = FastAPI()

from fastapi.responses import JSONResponse, PlainTextResponse

@app.get("/json-resp")
def json_response_example():
    content={
                "id": 1,
                "name": "Rahul",
                "age": 25,
                "department": "IT",
                "salary": 45000
    }
    return JSONResponse(
        content=content,
        status_code=200,
        headers={
            "X-APP-Name":"Employee Mangement API"
        }
    )
@app.get("/health",response_class=PlainTextResponse)
def health_check():
    return "Application is running successfully....!"