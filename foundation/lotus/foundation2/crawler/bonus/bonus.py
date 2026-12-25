import json
import time
from pathlib import Path

import requests

url = "https://wiki.biligame.com/blhx/api.php"
headers = {"User-Agent": "LotusWikiCrawler/1.0", "Accept-Encoding": "gzip"}
params = {
    "action": "query",
    "generator": "categorymembers",
    "gcmtitle": "Category:方案舰娘",
    "gcmlimit": 20,
    "prop": "revisions",
    "rvprop": "content",
    "rvslots": "main",
    "format": "json",
    "formatversion": 2,
    "maxlag": 5
}

pages = []
while True:
    response = requests.get(url, headers=headers, params=params, timeout=5)
    response.raise_for_status()
    data = response.json()
    pages.extend(data["query"]["pages"])
    if "continue" not in data:
        break
    params.update(data["continue"])
    time.sleep(1.2)

with open(Path(__file__).with_name("wiki.json"), "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False, indent=2)
print(f"共获取{len(pages)}个页面")
