from pathlib import Path
from uuid import uuid4
import os
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
DATA = Path(os.environ.get("THREEDAI_DATA_DIR", "./data")).resolve()
ASSETS = DATA / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
app = FastAPI(title="3DAI API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"], allow_credentials=False, allow_methods=["GET","POST"], allow_headers=["*"])
PROJECTS, JOBS = {}, {}
class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=2000)
class JobCreate(BaseModel):
    task_type: str = Field(pattern="^(text_to_3d|image_to_3d|texture)$")
    prompt: str = Field(default="", max_length=4000)
@app.get("/api/health")
def health():
    return {"status":"ok","product":"3DAI","version":app.version}
@app.get("/api/projects")
def list_projects():
    return list(PROJECTS.values())
@app.post("/api/projects")
def create_project(payload: ProjectCreate):
    pid = str(uuid4()); item = {"id":pid, **payload.model_dump()}; PROJECTS[pid] = item; return item
@app.post("/api/projects/{project_id}/assets")
async def upload_asset(project_id: str, file: UploadFile = File(...)):
    if project_id not in PROJECTS: raise HTTPException(404,"Project not found")
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in {".glb",".gltf",".obj",".stl",".ply",".png",".jpg",".jpeg",".webp"}: raise HTTPException(415,"Unsupported file extension")
    aid = str(uuid4()); target = ASSETS / (aid + suffix); size = 0
    with target.open("wb") as out:
        while True:
            chunk = await file.read(1024*1024)
            if not chunk: break
            size += len(chunk)
            if size > 100*1024*1024:
                out.close(); target.unlink(missing_ok=True); raise HTTPException(413,"File exceeds 100 MB limit")
            out.write(chunk)
    return {"id":aid,"project_id":project_id,"filename":Path(file.filename or "asset").name,"format":suffix[1:],"size_bytes":size}
@app.post("/api/projects/{project_id}/jobs")
def create_job(project_id: str, payload: JobCreate):
    if project_id not in PROJECTS: raise HTTPException(404,"Project not found")
    jid=str(uuid4()); job={"id":jid,"project_id":project_id,"task_type":payload.task_type,"prompt":payload.prompt,"status":"queued","progress":0,"provider":"demo","label":"DEMO — NOT AI GENERATION"}; JOBS[jid]=job; return job
@app.get("/api/jobs/{job_id}")
def get_job(job_id: str):
    if job_id not in JOBS: raise HTTPException(404,"Job not found")
    return JOBS[job_id]
