# FunVerse Studio

<p align="center"><strong>A free-first creative workspace for animation and visual storytelling.</strong></p>
<p align="center">
  <a href="https://github.com/ankarao4/FunVerse-Studio/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/ankarao4/FunVerse-Studio/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Status" src="https://img.shields.io/badge/status-early%20development-orange">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
  <img alt="Platforms" src="https://img.shields.io/badge/platform-web%20%7C%20desktop-6f42c1">
</p>

FunVerse Studio is an open-source, free-first creative studio foundation. **The current release is Phase 1**: a responsive React dashboard, FastAPI service, SQLite project metadata, and an Electron desktop development shell.

> **Early development:** AI generation, Blender automation, timeline editing, CGI/VFX, and audio production are planned modules, not shipped features.

## Live website

**FunVerse Studio:** [https://funverse-studio-djz0.onrender.com](https://funverse-studio-djz0.onrender.com)

## Current stack

- **Web:** React 18, TypeScript, Vite
- **API:** FastAPI, Pydantic
- **Local metadata:** SQLite
- **Desktop shell:** Electron development shell
- **Deployment:** Docker and Render Blueprint

## Repository layout

```text
apps/web       React + TypeScript interface
apps/desktop   Electron development shell
backend        FastAPI routes and SQLite persistence
docs           Project documentation
scripts        Local setup helpers
```

## Quick start

Requirements: Node.js 20+, npm, Python 3.10+.

```bash
git clone https://github.com/ankarao4/FunVerse-Studio.git
cd FunVerse-Studio
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
npm install
```

### Run the web app

Start the API and Vite server in separate terminals:

```bash
# Terminal 1
source .venv/bin/activate
npm run backend
```

```bash
# Terminal 2
npm run web
```

Open http://127.0.0.1:5173. API documentation: http://127.0.0.1:8765/docs.

### Run the desktop shell

With dependencies installed and your Python virtual environment active, run:

```bash
npm run desktop
```

This starts the local API, Vite development server, and Electron shell together. It is a development workflow, not yet a packaged desktop installer.

## Quality checks

```bash
python -m pip install -r backend/requirements-dev.txt
python -m pytest -q
npm run build
```

GitHub Actions runs backend tests and the frontend production build for pushes and pull requests.

## Render deployment

Create a Render Blueprint from this repository and let Render read `render.yaml`. The Docker image builds the Vite frontend and serves it with FastAPI from one web service. Check `/api/health` after deployment.

**Data warning:** Render's free filesystem is ephemeral. The current SQLite database is suitable for demos only and may be lost after restarts or redeployments. Do not store important project data until persistent storage or managed PostgreSQL is configured. See [Render Blueprint documentation](https://render.com/docs/blueprint-spec).

## Roadmap

1. Foundation (current)
2. Blender and 3D integration
3. Optional local AI integrations
4. Video editing timeline
5. CGI and VFX
6. Audio and voiceover
7. 2D, 2.5D, and stop-motion
8. Motion graphics
9. Creator workflows
10. Packaging, testing, and release hardening

## Project principles

- Prefer free and open-source tools where practical.
- Keep paid APIs optional.
- Be transparent about hardware and model limitations.
- Do not label planned modules as working features.
- Keep credentials, generated media, model weights, and local databases out of Git.

## Community and security

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes. Follow [SECURITY.md](SECURITY.md) for vulnerability reports. The project is licensed under the [MIT License](LICENSE).
