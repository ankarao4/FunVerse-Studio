import os, tempfile
from pathlib import Path
os.environ['FUNVERSE_DATABASE']=str(Path(tempfile.gettempdir())/'funverse_phase1_test.db')
from fastapi.testclient import TestClient
from backend.main import app

def test_health():
    with TestClient(app) as client:
        response=client.get('/api/health')
        assert response.status_code==200
        assert response.json()['status']=='online'

def test_project_lifecycle():
    with TestClient(app) as client:
        created=client.post('/api/projects',json={'name':'First Short','project_type':'3D Animation'})
        assert created.status_code==201
        project=created.json()
        assert client.get('/api/projects/'+project['id']).status_code==200
        assert client.delete('/api/projects/'+project['id']).status_code==204
