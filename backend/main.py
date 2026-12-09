from datetime import datetime,timezone
from pathlib import Path
from uuid import uuid4
from fastapi import FastAPI,HTTPException,Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import initialize_database,connection
from .schemas import ProjectCreate,ProjectRead
app=FastAPI(title="FunVerse Studio API",version="0.1.0")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173","null"],allow_methods=["GET","POST","DELETE"],allow_headers=["Content-Type"])
@app.on_event("startup")
def startup(): initialize_database()
def now(): return datetime.now(timezone.utc).isoformat()
@app.get("/api/health")
def health(): return {"status":"online","service":"FunVerse Studio API","version":"0.1.0","timestamp":now()}
@app.get("/api/projects",response_model=list[ProjectRead])
def list_projects():
    with connection() as db: rows=db.execute("SELECT * FROM projects ORDER BY updated_at DESC").fetchall()
    return [dict(r) for r in rows]
@app.post("/api/projects",response_model=ProjectRead,status_code=201)
def create_project(data:ProjectCreate):
    name=data.name.strip()
    if not name: raise HTTPException(422,"Project name cannot be blank.")
    stamp=now(); item={"id":str(uuid4()),"name":name,"project_type":data.project_type,"description":data.description.strip(),"created_at":stamp,"updated_at":stamp}
    with connection() as db:
        db.execute("INSERT INTO projects VALUES (:id,:name,:project_type,:description,:created_at,:updated_at)",item); db.commit()
    return item
@app.get("/api/projects/{project_id}",response_model=ProjectRead)
def get_project(project_id:str):
    with connection() as db: row=db.execute("SELECT * FROM projects WHERE id=?",(project_id,)).fetchone()
    if row is None: raise HTTPException(404,"Project not found.")
    return dict(row)
@app.delete("/api/projects/{project_id}",status_code=204)
def delete_project(project_id:str):
    with connection() as db: cur=db.execute("DELETE FROM projects WHERE id=?",(project_id,)); db.commit()
    if cur.rowcount==0: raise HTTPException(404,"Project not found.")
    return Response(status_code=204)

# Serve the production Vite build from the same origin as the API.
web_dist=Path(__file__).resolve().parent.parent/"apps"/"web"/"dist"
if web_dist.exists():
    app.mount("/",StaticFiles(directory=web_dist,html=True),name="web")
