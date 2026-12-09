# FunVerse Studio

Free-first creative studio foundation for web and desktop.

## Phase 1
React + TypeScript dashboard, FastAPI backend, SQLite project storage, Electron desktop development shell, responsive professional dark interface. AI generation, Blender animation, video editing, VFX and audio tools are later phases, not yet implemented.

## Requirements
Node.js 20+, Python 3.10+, npm.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
npm install
```
Terminal 1: `npm run backend`
Terminal 2: `npm run web`
Open http://localhost:5173

Desktop development: keep the Python environment active and run `npm run desktop`.

API: GET /api/health, GET /api/projects, POST /api/projects, GET /api/projects/{id}, DELETE /api/projects/{id}. Docs: http://127.0.0.1:8765/docs.

SQLite data is stored in backend/data/funverse_studio.db. Electron is currently a development shell; installers and bundled Python are future work. Backend binds to localhost. Do not expose it publicly without security hardening.

## Roadmap
1 Foundation · 2 Blender/3D · 3 AI engine · 4 Video editing · 5 CGI/VFX · 6 Audio · 7 2D/2.5D · 8 Motion graphics · 9 Content creator · 10 Testing/release

MIT License.
