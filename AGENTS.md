# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

This is a **Stored XSS security demo** with 3 services:

| Service | Tech | Port | Start command |
|---|---|---|---|
| `site1-api` (victim backend) | Python/FastAPI | 8000 | `uvicorn main:app --host 0.0.0.0 --port 8000 --reload` (from `site1-vulnerable/`) |
| `site1-frontend` (victim frontend) | React/Vite | 3001 | `npx vite --host 0.0.0.0 --port 3001` (from `site1-vulnerable/frontend/`) |
| `site2-attacker` (attacker server) | Python/FastAPI | 8001 | `uvicorn attacker:app --host 0.0.0.0 --port 8001 --reload` (from `site2-attacker/`) |

### Running without Docker

All services run natively without Docker. Python deps install to `~/.local`, so ensure `~/.local/bin` is on `PATH`:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

### Non-obvious caveats

- **No test suite exists** — there are no automated tests in this repository.
- **No linter/formatter configured** — no ESLint, Prettier, or Python linting tools are set up.
- **No build step required** — the frontend uses Vite dev server; there is no production build workflow needed for development.
- **In-memory data store** — the backend uses a Python list (`db`); all data is lost on service restart.
- **Frontend does not auto-load comments on mount** — `loadComments()` is only called after posting. To see existing comments, submit a new one.
- **Vite dev server port** — the Vite dev command in `package.json` uses port 3000, but we map it to 3001 to match `docker-compose.yml`. Use `--port 3001` when starting Vite natively.
- **`App.js` vs `App.jsx`** — both exist but only `App.jsx` is the active entry point (imported by `main.jsx`). Edit `App.jsx`, not `App.js`.
