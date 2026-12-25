import requests
import pandas as pd
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter
import json
from datetime import datetime, timezone
from pathlib import Path


def build_session():
    
    session = requests.session()

    retry = Retry(
        total=5,
        backoff_factor=1,
        status_forcelist=[],
        allowed_methods=[]
    )

    session.mount("https://",HTTPAdapter(max_retries=retry))
    
    return session





# def build_session():
#     session = requests.session()

#     retry = Retry(
#         total = 5,
#         backoff_factor=1,
#         status_forcelist=[429,500,2502,503,504],
#         allowed_methods=["GET"]
#     )
#     session.mount("https://",HTTPAdapter(max_retries=retry))

#     return session



def fetch_api(api:str, session = None ):
    
    session = session or build_session()
    
    response = session.get(
      api,
      timeout=10
    )

    
    
    response.raise_for_status()
    posts = response.json()
    df = pd.DataFrame(posts)

    return df


def save_data(records, out_dir: str = "data/raw") -> Path:
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = Path(out_dir) / f"comments_{ts}.jsonl"
    with path.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec) + "\n")
    return path

