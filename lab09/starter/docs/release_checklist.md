# Lab 9 — Release checklist (Team lead)

Release tag: **`v0.9-deploy`** · Branch protection on `main`: required checks **`test`** and **`docker`**.

## 1. Secrets & build context review
| Item | Result |
|---|---|
| `.env.example` contains only placeholders (`LLM_API_KEY=` empty, `API_ADMIN_KEY=change-me`, `SESSION_SALT=change-me-...`) | ✅ no real secret |
| `.env` is listed in `.gitignore` | ✅ |
| `.env` and `.env.*` (except `.env.example`) listed in `.dockerignore` | ✅ (added `.env.*` / `!.env.example`) |
| `*.db`, `.git/`, `.venv/`, caches, `tests/`, `redteam/report.md` excluded from image | ✅ |
| `.github/`, editor folders, `*.log` excluded from image | ✅ (added) |
| `docker history study-assistant-api:0.9` shows no secret | ☐ check after C1–C2 merged |

## 2. Pull requests to merge (in order)
| # | Owner | Branch | Content | CI green | Merged |
|---|---|---|---|---|---|
| 1 | Member 1 | `docs/lab09-release-checklist` | lab09 starter + this checklist | ☐ | ☐ |
| 2 | Member 2 | `feat/lab09-hello-docker` | D1–D4 warm-up Dockerfile | ☐ | ☐ |
| 3 | Member 3 | `feat/lab09-api-dockerfile` | C1–C2 API Dockerfile | ☐ | ☐ |
| 4 | Member 4–6 | compose / CI / runbook branches | C3 `ui` service, C4 pytest step + `docker` job, docs | ☐ | ☐ |

Review rule: at least 1 approval, CI green, no `.env`/`*.db` in the diff.

## 3. Branch protection (`main`)
- Require a pull request before merging (1 approval).
- Require status checks to pass: `test`, `docker` (the `docker` check appears after the CI job has run once on a PR).
- Require branches to be up to date before merging.

## 4. Release
```
git checkout main && git pull
docker compose up --build        # UI :8501, API :8000/health -> {"status":"ok"}
git tag -a v0.9-deploy -m "Lab 9: Docker + CI deployment"
git push origin v0.9-deploy
```
Rollback: run the previous image tag or `git revert` the bad commit and let CI rebuild (see `runbook.md`).

## 5. Submission
- LMS: repository link + tag link `https://github.com/nhvhuy2518-lab/assistant_core_lab/releases/tag/v0.9-deploy`.
