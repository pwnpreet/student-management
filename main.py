from fastapi import FastAPI
import models
from database import engine
from routers import students

app= FastAPI()

# create table automatically
models.Base.metadata.create_all(bind=engine)

# include routers
app.include_router(students.router)

@app.get("/")
def home():
    return {"message": "backend is working"}
