from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/jobs", tags=["jobs"])

# 模拟数据库
fake_jobs = [
    {"id": 1, "title": "Python Backend Engineer", "company": "Tech Corp", "location": "Beijing"},
    {"id": 2, "title": "Machine Learning Engineer", "company": "AI Labs", "location": "Shanghai"},
]

class Job(BaseModel):
    title: str
    company: str
    location: str

@router.get("/")
def list_jobs():
    return fake_jobs

@router.post("/")
def create_job(job: Job):
    new_job = {"id": len(fake_jobs) + 1, **job.dict()}
    fake_jobs.append(new_job)
    return new_job
