# FunVerse Studio

Free-first creative studio foundation for web and desktop.

## Live website

[Open FunVerse Studio](https://funverse-studio-djz0.onrender.com)

## Phase 1
React + TypeScript dashboard, FastAPI backend, SQLite project storage, Electron desktop development shell, responsive professional dark interface. AI generation, Blender animation, video editing, VFX and audio tools are later phases, not yet implemented.

## Run locally
Requirements: Node.js 20+, Python 3.10+, npm.
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
npm install
```
Run `npm run backend` and `npm run web` in separate terminals. Open http://localhost:5173.

## Deploy on Render
The repository includes a Docker-based Render Blueprint. In Render, choose **New + → Blueprint**, connect this repository, and select `render.yaml`. Render builds the React frontend into a Docker image and runs FastAPI, serving both from one HTTPS origin.

Health endpoint: `/api/health`. API docs: `/docs`.

**Storage note:** The free Render web service uses an ephemeral filesystem. The current SQLite database is suitable for a demo only; its contents may be lost when the service restarts or redeploys. Use a persistent disk (paid plan) or migrate to PostgreSQL before storing important projects.

## Roadmap
1 Foundation · 2 Blender/3D · 3 AI engine · 4 Video editing · 5 CGI/VFX · 6 Audio · 7 2D/2.5D · 8 Motion graphics · 9 Content creator · 10 Testing/release

MIT License.
