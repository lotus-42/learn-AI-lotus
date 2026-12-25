import csv
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

url = "https://jwch.fzu.edu.cn/jxtz.htm"
click_url = "https://jwch.fzu.edu.cn/system/resource/code/news/click/clicktimes.jsp"
file = Path(__file__).with_name("notice.csv")
session = requests.Session()


def fetch_page(url):
    response = session.get(url, timeout=15)
    response.raise_for_status()
    return BeautifulSoup(response.content, "html.parser", from_encoding="utf-8")


def get_attach(page, detail_url):
    names, counts, links = [], [], []
    for span in page.select("span[id^=nattach]"):
        a = span.parent.find("a")
        name = a.get_text(strip=True)
        link = urljoin(detail_url, a["href"])
        # 网页上的下载次数是后来通过 Ajax 加载的
        file_id = span["id"].removeprefix("nattach")
        params = {"wbnewsid": file_id, "owner": 1744984858,
                  "type": "wbnewsfile", "randomid": "nattach"}
        response = session.get(click_url, params=params, timeout=15)
        response.raise_for_status()
        names.append(name)
        counts.append(str(response.json()["wbshowtimes"]))
        links.append(link)

    
    return " | ".join(names), " | ".join(counts), " | ".join(links)


def download_one(name, link):
    # 文件名前加上附件编号，防止同名文件覆盖
    file_id = link.split("wbfileid=")[-1]
    name = re.sub(r'[\\/:*?"<>|]', "_", name)
    path = file.parent / "attachment" / f"{file_id}_{name}"
    with session.get(link, timeout=60, stream=True) as r:
        r.raise_for_status()
        with open(path, "wb") as f:
            for chunk in r.iter_content(8192):
                f.write(chunk)


def download():
    (file.parent / "attachment").mkdir(exist_ok=True)
    with open(file, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if not row["附件链接"]:
                continue
            names = row["附件名"].split(" | ")
            links = row["附件链接"].split(" | ")
            for name, link in zip(names, links):
                download_one(name, link)



urls = set()
if file.exists():
    with open(file, encoding="utf-8-sig") as f:
        urls = {row["详情链接"] for row in csv.DictReader(f)}

with open(file, "a", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    if f.tell() == 0:
        writer.writerow(["通知人", "标题", "日期", "详情链接", "正文", "附件名", "下载次数", "附件链接"])

    while len(urls) < 500:
        page = fetch_page(url)
        for link in page.select(".doclist_time ~ a[title]"):
            detail_url = urljoin(url, link["href"])
            if detail_url in urls:
                continue

            date = link.parent.span.get_text(strip=True)
            poster = link.parent.span.next_sibling.strip(" \r\n\t【】")
            title = link["title"].strip()
            detail_page = fetch_page(detail_url)
            body = detail_page.select_one("[id^=vsb_content]")
            content = body.get_text(strip=True)
            attach = get_attach(detail_page, detail_url)

            writer.writerow([poster, title, date, detail_url, content, *attach])
            f.flush()
            urls.add(detail_url)
            if len(urls) == 500:
                break

        print(f"读取到{len(urls)}条信息")
        next_link = page.find("a", string="下页")
        url = urljoin(url, next_link["href"])

#下载附件
download()
