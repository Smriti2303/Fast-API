# FastAPI contract studio

[**Launch interactive workbench**](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=fastapi) · [Original code](https://github.com/Smriti2303/Fast-API/tree/main) · [Portfolio](https://smriti2303.github.io/smriti-portfolio/)

## What it does

Browser-local REST CRUD simulation plus new Python HTTP API and contract tests.

**Scope:** Local browser simulation; separate HTTP starter uses in-memory state.

## Visual preview

[![Actual tested application interface](https://raw.githubusercontent.com/Smriti2303/smriti-portfolio/main/demos/lab/screenshots/fastapi.jpg)](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=fastapi)

Screenshot captured by the portfolio browser test workflow. Select it to launch the workbench.

## Run locally

No installation is needed for the browser workbench. From the repository root, run:

```bash
python -m http.server 8080
```

Open `http://localhost:8080/workbench/`. Reset sample restores the original fixtures. Toggle Theme to switch light/dark appearance. CSV exports neutralize spreadsheet formula prefixes.

```bash
node --test workbench/test.cjs
```

The tests cover shared data-processing functions. Responsive, interactive checks run in the [portfolio repository](https://github.com/Smriti2303/smriti-portfolio/actions).

## Run the HTTP API

```bash
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8000
python -m pytest -q
```

Swagger UI: http://127.0.0.1:8000/docs. Data is in memory and resets on restart.



## Interactive acceptance walkthrough

[Open the live workbench](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=fastapi) · [Run the portfolio's live QA checks](https://smriti2303.github.io/smriti-portfolio/qa/index.html)

Create sample resources, send partial PATCH updates, validate positive integer IDs, and examine response codes and bodies.

The browser workbench uses synthetic data and simulates the listed workflows; it does not connect to production services or perform real transactions. Run `node --test workbench/test.cjs` to verify the shared local data-processing engine.
