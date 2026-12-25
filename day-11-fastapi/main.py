from fastapi import FastAPI
from routers.employees import router as employee_router

app = FastAPI(title="Employee Management API")

app.include_router(employee_router)


@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}