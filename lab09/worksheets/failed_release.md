# Lab 9 homework — simulate a failed release

1. Create a branch `test/failed-release` (executed on `docs/lab09-worksheets`, PR #44).
2. Break something on purpose (added `test_intentional_h1_failure()` with `assert 1 == 2` to `tests/test_my_regressions.py`, commit `93cec4c`).
3. Open a pull request. Watch GitHub Actions.

| Question | Your answer |
|---|---|
| Which job failed? At which step? | Job **`test`** failed at step **`Check formatting with Ruff`** (`ruff format --check .`), which also caused **`Run tests with Pytest`** to be **`skipped`** (Run ID: [`47651501123`](https://github.com/nhvhuy2518-lab/assistant_core_lab/actions/runs/47651501123)). Locally, `pytest -q` also failed with `FAILED tests/test_my_regressions.py::test_intentional_h1_failure - assert 1 == 2`. |
| Paste the key error line from the log | `Would reformat: tests/test_my_regressions.py` / `1 file would be reformatted, 200 files already formatted` (`##[error]Process completed with exit code 1.`) |
| Did the `docker` job run? Why / why not? | **No (skipped / not executed).** Because the `docker` build job depends on `needs: test`, any failure in the `test` job prevents `docker` from running; in the current root `.github/workflows/ci.yml`, only the `test` job is defined and it stopped immediately when `Check formatting with Ruff` failed. |
| Could this change be merged with branch protection on? | **No.** With branch protection requiring the `test` status check to pass, GitHub blocks merging PR #44 until the failing check is resolved. |
| How did you fix it (commit link)? | Reverted `tests/test_my_regressions.py` cleanly back to `origin/main` (`git checkout origin/main -- tests/test_my_regressions.py`), verified `ruff check .`, `ruff format --check .` (201 files formatted), and `pytest -q` (38 passed), then pushed the clean worksheet commit on `docs/lab09-worksheets` ([PR #44](https://github.com/nhvhuy2518-lab/assistant_core_lab/pull/44)). |

* **Red CI Run (H1 Failure):** https://github.com/nhvhuy2518-lab/assistant_core_lab/actions/runs/47651501123
* **Green CI Run (After Fix):** Updated on [PR #44](https://github.com/nhvhuy2518-lab/assistant_core_lab/pull/44) after pushing the revert & worksheets commit.

## H2: Twelve-Factor App Reflection

Our project follows **Factor V (Build, release, run)** by having GitHub Actions build immutable Docker images tagged with each commit SHA (`${{ github.sha }}`) and combining them with environment-specific `.env` configurations at runtime without modifying the packaged code. It also enforces **Factor X (Dev/prod parity)** by running the exact same containerized API and UI services via `docker compose` across local development machines, CI smoke tests, and staging environments.
