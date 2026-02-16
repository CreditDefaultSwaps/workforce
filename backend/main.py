from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="WorkForce API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "WorkForce API is live", "status": "operational"}

@app.get("/api/employees")
def get_employees():
    return {"employees": [{"id": "1", "name": "Sarah", "role": "sales_rep"}]}

@app.post("/api/employees/hire")
def hire_employee(name: str, role: str = "sales_rep"):
    return {"message": f"Hired {name} as {role}", "employee_id": "123"}
