import functions_framework
import requests
from google.cloud import bigquery

@functions_framework.http
def fetch_box_office(request):
    # --- 1. CONFIGURATION ---
    # Replace the text inside the quotes with your real TMDB API key
    tmdb_api_key = "YOUR_REAL_API_KEY_HERE" 
    
    # Target path format: "project-id.dataset_name.table_name"
    table_id = "box-office-tracker-500614.movies_data.daily_revenue"    
    # --- 2. FETCH DATA FROM TMDB ---
    now_playing_url = f"https://api.themoviedb.org/3/movie/now_playing?api_key={tmdb_api_key}&language=en-US&page=1"
    response = requests.get(now_playing_url)
    movies = response.json().get('results', [])[:10] 
    
    rows_to_insert = []
    
    for movie in movies:
        movie_id = movie['id']
        details_url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={tmdb_api_key}&language=en-US"
        details = requests.get(details_url).json()
        
        rows_to_insert.append({
            "title": details.get("title", "Unknown"),
            "release_date": details.get("release_date", "1970-01-01"),
            "revenue": details.get("revenue", 0),
            "budget": details.get("budget", 0)
        })
        
    # --- 3. SEND TO BIGQUERY ---
    bq_client = bigquery.Client()
    errors = bq_client.insert_rows_json(table_id, rows_to_insert)
    
    if not errors:
        return f"Success! Added {len(rows_to_insert)} movies to BigQuery.", 200
    else:
        return f"Error inserting data: {errors}", 500