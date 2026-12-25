# 疯狂的第一天

这是一个命令行图片：

![png1](pic/image-20261209194354897.png)

## 疯狂的第二天

[这是一个链接](https://github.com/west2-online/learn-AI/blob/main/docs/work-2026/foundation/foundation0.md)

### 疯狂的第三天

这是一个代码块

```python
import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def fetch_page(url):
    response = requests.get(url,timeout =15)
    response.raise_for_status()
    return BeautifulSoup(response.content,"html.parser")

url = "https://jwch.fzu.edu.cn/jxtz.htm"

#嵌套字典
datas = {}

for i in range(2):
    page = fetch_page(url)
    links = page.find_all("a",href = re.compile(r"info/.*\.htm$"))

    for link in links:
        #获取详情页
        detail_url = urljoin(url,link["href"])
        detail_page = fetch_page(detail_url)

        #获取正文,通知人，标题，时间
        body = detail_page.find(id = "vsb_content").get_text()
        poster = detail_page.find("a", href=re.compile(r"\.\./\.\./jxtz/.*\.htm$")).get_text()
        title = detail_page.find("h4",align = "center").get_text()
        time = detail_page.find("span", class_= "xl_sj_icon").get_text()

        datas[detail_url] = {}

        datas[detail_url]["body"] = body
        datas[detail_url]["poster"] = poster
        datas[detail_url]["title"] = title
        datas[detail_url]["time"] = time

        #获取附件信息

        attach_link = detail_page.find("a",string = re.compile(r"附件 : .*"))
        if  attach_link is None:
            continue
        attach_link = urljoin(detail_url,attach_link["href"])

        attach_raw_name = detail_page.find("a",string = re.compile(r"附件 : .*")).get_text()
        attach_name = re.search(r"附件 : (.*)\..*",attach_raw_name).group(1)
        attach_cnt = detail_page.find("span",id =re.compile(r"nattach.*")).string

        #下载附件到本地
        with requests.get(attach_link,timeout = 60,stream = True) as r:
            with open("attachment","wb") as f:
                for chunk in r.iter_content(chunk_size = 8192):
                    f.write(chunk)

    next_link = page.find("a",string = "下页")
    next_link = urljoin(url,next_link["href"])
    url = next_link

print(f"读取到{len(datas)}条信息")
```

#### 疯狂的第四天

这是一个意义不明的表格

| 1 | 2 |
| :---: | :---: |
| 3 | 4 |
| 5 | 6 |
