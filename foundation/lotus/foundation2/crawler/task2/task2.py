import csv
import socket
import time
from pathlib import Path

from DrissionPage import ChromiumOptions, ChromiumPage
from DrissionPage.common import make_session_ele

url = "https://www.zhihu.com/topic/19554298/top-answers"
file = Path(__file__).with_name("zhihu.csv")


def start_browser():
    
    profile = Path.home() / ".lotus" / "zhihu-chrome"
    options = ChromiumOptions().set_user_data_path(profile)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        options.set_local_port(sock.getsockname()[1])
    return ChromiumPage(options)


def check_page(page):
    page.wait.doc_loaded()
    status = page.run_js("return performance.getEntriesByType('navigation')[0]?.responseStatus")
    if status in (403, 429) or "暂时限制本次访问" in page.ele("tag:body").text:
        raise PermissionError(f"知乎暂时限制访问（HTTP {status}），已保留进度")
    return status not in (404, 410)


def open_question(browser, link):
    
    href = link.attr("href")
    link.click()
    for i in range(20):
        tabs = browser.get_tabs(url=href)
        if tabs:
            break
        time.sleep(0.5)
    if not tabs:
        print("问题页未打开")
        return

    page = tabs[0]
    if check_page(page) and "/answer/" in page.url:
        button = page.ele("css:a.ViewAll-QuestionMainAction", timeout=5)
        if button:
            button.click()
            page.wait.url_change("/answer/", exclude=True, timeout=8)
            time.sleep(1)
            check_page(page)
    return page


def get_answers(page, online):
    answers = []
    if online:
        page.ele("css:.AnswerItem", timeout=10)
        page.actions.move_to((350, 400))

    for i in range(22):
        # 滚动时旧回答可能从页面上消失，所以每次都先保存当前的文字
        items = page.s_eles("css:.AnswerItem .RichContent-inner") if online else page.eles("css:.AnswerItem .RichContent-inner")
        for item in items:
            text = item.text.replace("\u200b", "").strip()
            if text and text not in answers and not text.endswith("阅读全文"):
                answers.append(text)
            if len(answers) == 10:
                return answers
        if not online:
            break
        page.actions.scroll(delta_y=700)
        time.sleep(0.65)
    return answers


def load_data():
    done = {}
    if file.exists():
        with open(file, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                answer = row["回答信息"]
                if answer and answer.strip():
                    group = done.setdefault(row["问题名"], {})
                    group[answer.strip()] = row["问题具体内容"]
    return {title: group for title, group in done.items() if len(group) == 10}


def save(done):
    # 整题写完再替换，防止中断时留下半条记录
    temp = file.with_suffix(".tmp")
    with open(temp, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["问题名", "问题具体内容", "回答信息"])
        for title, group in done.items():
            for answer, content in group.items():
                writer.writerow([title, content, answer])
    temp.replace(file)


def read_question(page, done, online=True):
    title = page.ele("tag:h1")
    if not title or title.text in done:
        return
    title = title.text

    if online:
        button = page.ele("css:.QuestionRichText-more", timeout=0)
        if button and "收起" not in button.text:
            button.click()
            time.sleep(0.5)

    detail = page.ele("css:.QuestionHeader-detail .RichText, .QuestionRichText .RichText", timeout=0)
    content = detail.text if detail else ""
    answers = get_answers(page, online)
    if len(answers) < 10:
        print(f"只读到{len(answers)}条文字回答，跳过：{title}")
        return

    done[title] = dict.fromkeys(answers, content)
    save(done)
    print(f"已保存{len(done)}个问题")


def read_files(files, done):
    from email import policy
    from email.parser import BytesParser

    for path in files:
        if path.suffix.lower() in (".mhtml", ".mht"):
            message = BytesParser(policy=policy.default).parsebytes(path.read_bytes())
            html = message.get_body(("html",)).get_content()
        else:
            html = path.read_text(encoding="utf-8")
        read_question(make_session_ele(html), done, online=False)
        if len(done) == 20:
            break


def crawl(browser, topic, done):
    seen = set()
    for i in range(12):
        for link in topic.eles('css:h2 a[href*="/question/"]'):
            title = link.text.strip()
            if not title or title in seen or title in done:
                continue
            seen.add(title)
            print(f"正在读取第{len(done) + 1}题：{title[:30]}")
            page = open_question(browser, link)
            if page:
                read_question(page, done)
                page.close()
            if len(done) == 20:
                return
            time.sleep(3)
        topic.scroll.to_bottom()
        time.sleep(2)


def main():
    done = load_data()
    if len(done) >= 20:
        print("已经收齐20个问题")
        return

    folder = file.parent / "pages"
    files = [p for p in folder.glob("*") if p.suffix.lower() in (".html", ".htm", ".mhtml", ".mht")]
    if files:
        read_files(files, done)
        return

    page = start_browser()
    try:
        page.get("https://www.zhihu.com/signin?next=%2Ftopic%2F19554298%2Ftop-answers", retry=0)
        print("请在新窗口登录。如未自动跳转，请打开", url)
        for i in range(300):
            topic = page.latest_tab
            if topic.url.startswith(url) and topic.ele('css:a[href*="/question/"]', timeout=0):
                break
            time.sleep(1)
        else:
            print("等待话题页超时")
            return
        crawl(page, topic, done)
    except PermissionError as e:
        print(e)
    finally:
        page.quit()


if __name__ == "__main__":
    main()
