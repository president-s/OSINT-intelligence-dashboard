#This file holds the project configuration setting. What this means is that the file will hold API keys, API URLs, default queries, page sizes and database paths. The aim is to keep those things in one place so the rest of the code can be imported cleanly.
#It's purpose is to keep all values that control the system in one place, instead of scattering them across multiple files.

import os #Import python's bult-in os module to access environment variables and file paths
from dotenv import load_dotenv #Import the load_dotenv function from the python-dotenv package to load environment variables from a .env file, e.g. my api key

load_dotenv() #Loads environment variables from the .env file into the runtime enviroment, so they can be accessed securely in code

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
NEWS_API_URL = "https://newsapi.org/v2/everything"

# Construct a well‑formed boolean query for NewsAPI. Both top‑level
# groups are wrapped in parentheses so that the AND applies to the entire
# set of geopolitical terms versus the set of incident keywords.
GEOPOLITICAL_QUERY = (
    "(Ukraine OR Iran OR NATO OR Russia OR United Kingdom OR Israel OR United States)"
    " AND "
    "(airstrike OR missile OR drone OR sanctions OR NATO OR cyberattack OR naval "
    "OR defence OR military base OR invasion OR war OR conflict OR attack OR "
    "strike OR battle)"
)

PAGE_SIZE = 20 #Max news articles in one request

DATABASE_URL = "sqlite:///data/osint.db" 
