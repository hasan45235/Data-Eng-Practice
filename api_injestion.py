import requests
import pandas as pd


response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1},
    timeout=10
)

response.raise_for_status()

posts = response.json()
df = pd.DataFrame(posts)

print(df)