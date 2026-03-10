#Takes df_news and turns the pandas dataframe into a SQL database. The engine is the database connection.

import pandas as pd

def save_news(df_news: pd.DataFrame, engine) -> None: 
    """Save the latest news snapshot to the database."""

    df_to_save = df_news.copy() #A copy of the input DataFrame is created to avoid modifying the original data outside of this function.

    df_to_save["ingested_at"] = pd.Timestamp.utcnow() #A new column 'ingested_at' is added to the DataFrame, which records the current UTC timestamp. This allows us to track when each news article was ingested into the database.

    df_to_save.to_sql(
        "news_events",
        engine,
        if_exists="append",
        index=False
    )
