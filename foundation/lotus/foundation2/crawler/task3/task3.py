import csv
import json
from pathlib import Path

import requests
from bs4 import BeautifulSoup

url = "https://summer.ospp.ac.cn/api/"
session = requests.Session()


def get_data(api, params):
    response = session.post(url + api, json=params, timeout=30)
    response.raise_for_status()
    return response.json()


def get_requirements(items):
    result = []
    for item in items:
        if item:
            if item["title"]:
                result.append(item["title"])
            result.extend(item["children"])
    return result


file = Path(__file__).with_name("project.csv")
with open(file, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["项目编号", "项目名", "项目难度", "技术领域标签", "项目简述", "项目产出要求"])

    
    params = {"pageNum": 1, "pageSize": 50, "year": "2026", "lang": "zh"}
    while True:
        data = get_data("getProList", params)
        for project in data["rows"]:
            code = project["programCode"]
            tags = [tag[-1] for tag in json.loads(project["techTag"])]
            detail = get_data("getProDetail", {"programId": code, "type": "org"})
            desc = BeautifulSoup(detail["programDesc"], "html.parser").get_text(strip=True)
            requirements = get_requirements(detail["outputRequirement"])
            writer.writerow([code, project["programName"], project["difficulty"],
                             "、".join(tags), desc, "\n".join(requirements)])

        print(f"第{params['pageNum']}页爬取完成")
        if params["pageNum"] * params["pageSize"] >= data["total"]:
            break
        params["pageNum"] += 1
