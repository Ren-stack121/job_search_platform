from fastapi import FastAPI
from app.routers import jobs

app = FastAPI(title="Job Search Platform")

app.include_router(jobs.router)

@app.get("/")
def root():
    return {"message": "Welcome to Job Search Platform API"}
