from pathlib import Path
import json
import time
from datetime import datetime, timedelta, timezone
import requests

LOG_URL = "https://api.torn.com/v2/user/log"
DATA_PATH = Path(__file__).with_name("data.json")
ITEMS_URL = "https://api.torn.com/v2/torn/items"
ITEMS_PATH = Path(__file__).with_name("items.json")
ENV_PATH = Path(__file__).with_name(".env")


def load_api_key():
    # utf-8-sig also handles the hidden BOM some editors add
    for line in ENV_PATH.read_text(encoding="utf-8-sig").splitlines():
        name, _, value = line.partition("=")
        if name.strip() == "TORN_API_KEY":
            value = value.strip()
            if not value or value == "your_torn_api_key_here":
                raise SystemExit("Set TORN_API_KEY in .env first")
            return value
    raise SystemExit("TORN_API_KEY not found in .env")

def fetch_log(key, url):
    headers = {
               "Authorization": f"ApiKey {key}"
    }
    response = requests.get(url, headers=headers, timeout=30)

    response.raise_for_status()

    data = response.json()
    if "error" in data:
        raise SystemExit(f"Torn API error: {data['error']}")
    return data
def save_data(data):
        DATA_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
def fetch_day(key):
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    start = (today - timedelta(days=1)).timestamp()
    end = today.timestamp()

    url = LOG_URL
    entries = {}
    while url:
        data = fetch_log(key, url)
        batch = data["log"]
        if not batch:
            break
        for e in batch:
            if start <= e["timestamp"] < end:
                entries[json.dumps(e, sort_keys=True)] = e
        if min(e["timestamp"] for e in batch) < start:
            break
        url = data["_metadata"]["links"]["prev"]
        time.sleep(1)
    return list(entries.values())
if __name__ == "__main__":
    key = load_api_key()
    entries = fetch_day(key)
    save_data({"log": entries})
    print(f"Saved {len(entries)} entries")
    if not ITEMS_PATH.exists():
        items = fetch_log(key, ITEMS_URL)
        ITEMS_PATH.write_text(json.dumps(items, indent=2), encoding="utf-8")