# AdInsights – Advertising Campaign Analytics Dashboard

AdInsights is a web-based advertising campaign analytics dashboard built using **Python, FastAPI, MySQL, and Chart.js**. It helps users store campaign data, calculate key advertising performance metrics, and visualize campaign performance.
## Dashboard Preview

![AdInsights Dashboard](screenshots/dashboard.png)
## Features

- **Campaign Management:** Store advertising campaign records in MySQL.
- **Performance Metrics:** Calculate Click-Through Rate (CTR), Cost Per Click (CPC), and Conversion Rate.
- **Campaign Creation:** Add new campaigns through an interactive web form.
- **Data Visualization:** Compare campaign CTR and conversion rates using Chart.js bar charts.
- **Backend API:** Use FastAPI to handle application requests.

## Tech Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| Visualization | Chart.js |
| Database Connectivity | PyMySQL |

## Project Structure

```text
AdInsights/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── dashboard.html
│   └── test_db.py
├── screenshots/
│   └── dashboard.png
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/manvitha2005-rgb/AdInsights.git
   cd AdInsights
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Configure your `.env` file with your MySQL password:

   ```env
   DB_PASSWORD=your_mysql_password
   ```

5. Make sure MySQL is running and the `adinsights` database and `campaigns` table are created.

6. Start the application:

   ```bash
   python -m uvicorn main:app --app-dir backend --port 8001
   ```

7. Open the dashboard:

   http://127.0.0.1:8001/dashboard

## Security

- Database credentials are stored in environment variables.
- The `.env` file is excluded using `.gitignore`.
- Never commit passwords, API keys, or other secrets to GitHub.

## Author

**Manvitha Palakurthy**

GitHub: [manvitha2005-rgb](https://github.com/manvitha2005-rgb)