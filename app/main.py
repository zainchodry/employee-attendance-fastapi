from fastapi import FastAPI
from app.database import *
from app.routes import users, employee, reports


app = FastAPI()

Base.metadata.create_all(engine)

app.include_router(users.router)
app.include_router(employee.router)
app.include_router(reports.router)



