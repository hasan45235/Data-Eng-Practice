# from datetime import datetime, timezone

# timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
# print(timestamp)

import pandas as pd
data = [
    {"id": 1, "name": "Ali", "address": {"city": "Karachi"}},
    {"id": 2, "name": "Sara", "skills": ["Python", "SQL"]}
]

df = pd.json_normalize(data)
print(df)