# src/pipeline/extract.py
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def build_session(api_key: str | None = None) -> requests.Session:
    session = requests.Session()
    retry = Retry(
        total=5,
        backoff_factor=1,                       
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
    )
    session.mount("https://", HTTPAdapter(max_retries=retry))
    if api_key:
        session.headers["Authorization"] = f"Bearer {api_key}"
    return session


def fetch_paginated(url: str, page_size: int = 50, max_pages: int | None = None, session=None):
    """Generator: yields one record at a time, page after page."""
    session = session or build_session()
    page = 1
    while True:
        resp = session.get(url, params={"_page": page, "_limit": page_size}, timeout=10)
        resp.raise_for_status()
        rows = resp.json()
        if not rows:
            break
        yield from rows
        if max_pages and page >= max_pages:
            break
        page += 1


def save_raw(records, out_dir: str = "data/raw") -> Path:
    """Write JSON Lines with the ingestion timestamp in the filename."""
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = Path(out_dir) / f"comments_{ts}.jsonl"
    with path.open("w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec) + "\n")
    return path