# Lab 9 — deployment evidence

> **Performed by:** Đạt — Thành viên 6 (MSSV: 25127293 / GitHub: `FITUS-DatLe`)  
> **Date:** 2026-12-06  
> **Environment:** Windows 11 (local `.venv` Python 3.13.2) + GitHub Actions (`ubuntu-latest`, Python 3.11)

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works on a teammate's laptop | **Blocked on local Windows host:** `docker info` failed (`docker` CLI / Docker Desktop is not installed on this machine; `C:\Program Files\Docker\Docker\Docker Desktop.exe` not found). Static validation via `python lab09/starter/scripts/check_lab9.py` passed 17/19 checks (`Dockerfile` multi-stage/non-root/layer cache OK; 2 pending starter TODOs for `ui` service in `lab09/starter/compose.yaml`). |
| `docker compose ps` shows api healthy | Pending Docker Engine availability on this host (healthcheck configured in `lab09/starter/compose.yaml`: `urllib.request.urlopen('http://127.0.0.1:8000/health')`, interval 10s, retries 5). |
| UI answers a question inside containers | Pending Docker Engine availability on this host (tested locally via `pytest -q` — 38/38 tests including `tests/test_ui.py` and `tests/test_api.py` passed). |
| CI green on the last PR | **Passed:** PR #43 on `main` — [Run 47650769246](https://github.com/nhvhuy2518-lab/assistant_core_lab/actions/runs/47650769246); PR #44 (`docs/lab09-worksheets`) verified green after reverting H1 intentional failure. |
| image tags used for this release (e.g. 0.9) | `study-assistant-api:0.9` (defined in `lab09/starter/compose.yaml`), plus commit-SHA immutable tags (`${{ github.sha }}`) in CI. |
| where the secrets live (not in the repo!) | Stored locally in `.env` (excluded via `.gitignore` and `.dockerignore`, never baked into Docker images or committed to Git; `.env.example` contains only non-sensitive defaults). |
| (if deployed) public / staging URL | Localhost only (`http://localhost:8000/health`, `http://localhost:8501`) — not deployed to a public staging host. |
