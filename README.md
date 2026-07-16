# Serverless Box Office Analytics Pipeline on GCP

An end-to-end, automated data engineering pipeline that tracks daily box office and movie financial data, stores structured datasets in a cloud data warehouse, and populates a live dashboard.

## 📊 Live Dashboard
👉 https://datastudio.google.com/reporting/e5eb25f2-8d39-4f5d-ba30-a3bf8557e549

## 🏗️ Architecture & Data Flow
1. **Trigger:** **Google Cloud Scheduler** triggers an HTTP request every morning at 9:00 AM.
2. **Compute:** A serverless **Cloud Run function** written in Python awakes, handles authorization, and sends dynamic requests to the TMDB API.
3. **Ingestion & Processing:** The script cleans and structures the raw JSON payload containing movie titles, budgets, and revenues.
4. **Data Warehouse:** The processed records are appended via the Google Cloud Client Library into **BigQuery** tables.
5. **BI Layer:** **Looker Studio** reads natively from BigQuery to update charts automatically without manual intervention.

## 🛠️ Tech Stack
* **Cloud Platform:** Google Cloud Platform (GCP)
* **Services:** Cloud Run functions, BigQuery, Cloud Scheduler
* **Language & Libraries:** Python 3.10+, Requests, Google Cloud BigQuery Client
* **Visualization:** Looker Studio

## 🚀 How to Replicate
1. Set up a BigQuery dataset named `movies_data` with a table named `daily_revenue`.
2. Deploy the code in `main.py` and `requirements.txt` as a 2nd-gen Cloud Run function.
3. Configure a daily Cloud Scheduler trigger directed at the function's public endpoint URL.
