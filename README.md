# AdInsights

A campaign analytics dashboard built with FastAPI, MySQL and Chart.js.

## Features
- Stores advertising campaigns in MySQL
- Calculates CTR, CPC and conversion rate
- Adds new campaigns through a web form
- Compares CTR and conversion rate in a bar chart

## Run
1. Activate the environment: `.\venv\Scripts\Activate.ps1`
2. Start the server: `python -m uvicorn main:app --app-dir backend --port 8001`
3. Open http://127.0.0.1:8001/dashboard

MySQL must be running, with the `adinsights` database and `campaigns` table.