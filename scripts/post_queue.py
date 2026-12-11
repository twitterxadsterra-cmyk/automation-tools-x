"""Post due items from queue.json using the official X API (OAuth 1.0a user context).

Credentials come from the X_ACCOUNTS_JSON environment variable (GitHub Secret):
{"@handle": {"api_key": "...", "api_secret": "...",
             "access_token": "...", "access_secret": "..."}}

Only accounts whose owner authorized the app can post. X bills per post;
posts containing a URL cost more. Items are removed from queue.json after
a successful post; failures stay in the queue and are printed.
"""
import json
import os
import sys
from datetime import datetime, timezone

import requests
from requests_oauthlib import OAuth1

QUEUE = os.path.join(os.path.dirname(__file__), "..", "queue.json")
API_URL = "https://api.x.com/2/tweets"


def load_queue():
    if not os.path.exists(QUEUE):
        return []
    with open(QUEUE, encoding="utf-8") as f:
        return json.load(f)


def is_due(item, now):
    when = item.get("scheduled_at")
    if not when:
        return True
    try:
        return datetime.fromisoformat(when.replace("Z", "+00:00")) <= now
    except ValueError:
        return True


def main():
    raw = os.environ.get("X_ACCOUNTS_JSON", "").strip()
    if not raw:
        print("X_ACCOUNTS_JSON secret is not set. Nothing posted.")
        return 0
    accounts = json.loads(raw)
    queue = load_queue()
    now = datetime.now(timezone.utc)
    remaining = []
    for item in queue:
        if not is_due(item, now):
            remaining.append(item)
            continue
        creds = accounts.get(item.get("account", ""))
        if not creds:
            print(f"No credentials for {item.get('account')}; keeping in queue.")
            remaining.append(item)
            continue
        auth = OAuth1(
            creds["api_key"],
            creds["api_secret"],
            creds["access_token"],
            creds["access_secret"],
        )
        resp = requests.post(API_URL, json={"text": item["text"]}, auth=auth, timeout=30)
        if resp.status_code in (200, 201):
            print(f"Posted for {item['account']}: {resp.json().get('data', {}).get('id')}")
        else:
            print(f"Failed for {item['account']}: {resp.status_code} {resp.text[:300]}")
            remaining.append(item)
    with open(QUEUE, "w", encoding="utf-8") as f:
        json.dump(remaining, f, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
