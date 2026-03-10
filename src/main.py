
from src.config.settings import (
    NEWS_API_KEY,
    GEOPOLITICAL_QUERY,
    PAGE_SIZE
)
from src.ingestion.fetch_news import fetch_news
from src.processing.normalise_news import normalise_news
from src.database.connection import get_engine
from src.database.save_news import save_news

def main():
    if not NEWS_API_KEY:
        raise ValueError("NEWS_API_KEY is not set. Please set it in the .env file.")

    print("Fetching news articles...")
    articles = fetch_news(
        api_key = NEWS_API_KEY,
        query = GEOPOLITICAL_QUERY,
        page_size = PAGE_SIZE
    )
    print(f"Articles fetched: {len(articles)}")

    print("Normalising news articles...")
    df_news = normalise_news(articles)

    print(f"Rows in DataFrame: {len(df_news)}")

    print("Connecting to database...")
    engine = get_engine()

    print("Saving news articles to database...")
    save_news(df_news, engine)

    print("News pipeline completed successfully.")

if __name__ == "__main__":
    main()