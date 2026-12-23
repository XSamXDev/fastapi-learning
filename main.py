from fastapi import FastAPI

from src.task.router import task_routes
from src.user.router import user_routes
from src.utils.db import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(title="Task Management Application")
app.include_router(task_routes)
app.include_router(user_routes)


@app.get("/health")
def health_check():
    return {"status": "All Good Here"}


@app.get("/")
def test():
    return "Welcome to FastAPI Server"
