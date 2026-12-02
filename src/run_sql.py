import pandas as pd
from src.generate_data import engine  

with open("sql/01_city_conversion.sql", "r", encoding="utf-8") as file:
    query = file.read()

df = pd.read_sql(query, engine)
print(df.to_string(index=False))