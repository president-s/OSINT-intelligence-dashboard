import requests
from src.config.settings import NEWS_API_URL

def fetch_news(api_key: str, query: str, page_size: int = 20) -> list: #This function encapsulates the logic required to query NewsAPI and retrieve articles matching a specified search query.

    params = { #Parameter dictionary is constructed to specify the search query, language filter, etc by NewsAPI endpoint. The API key is included for authentication.
        "q" : query,
        "language" : "en",
        "sortBy" : "publishedAt",
        "pageSize" : page_size,
        "apiKey" : api_key
    }

    response = requests.get(NEWS_API_URL, params=params, timeout = 20) #The request.get() method is used to send a GET request to the NewsAPI endpoint with the specified parameters. A timeout of 20 seconds is set to prevent hanging if the API is unresponsive.
    data = response.json() #JSON responses from the API are parsed into a Python dictionary for easier access to the data.
    status_code = data.get("status") 

    if response.status_code != 200 or status_code != "ok": #Error check to see if HTTP response code is not 200 or 'ok'
        raise RuntimeError(
            f"NewsAPI error: http={response.status_code}, "
            f"status={status_code}, message={data.get('message')}"
        )

    return data.get("articles", []) 