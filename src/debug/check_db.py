import pandas as pd
from src.database.connection import get_engine

engine = get_engine()

df = pd.read_sql("SELECT title, published_at, description, source FROM news_events LIMIT 10", engine)

print(df)