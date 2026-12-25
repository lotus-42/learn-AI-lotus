const topic = "/topic/19554298/top-answers"
const wait = ms => new Promise(resolve => setTimeout(resolve, ms))
const text = el => el?.innerText.replace(/\u200b/g, "").trim() || ""
const all = selector => [...document.querySelectorAll(selector)]
const questionId = () => location.pathname.match(/^\/question\/(\d+)/)?.[1]
const storage = chrome.storage.local

const box = document.createElement("div")
box.style.cssText = "position:fixed;right:16px;bottom:24px;z-index:2147483647"
const ui = box.attachShadow({mode:"closed"})
ui.innerHTML = '<style>section{font:14px/1.6 system-ui;background:white;color:#223048;padding:14px;border:1px solid #abc;border-radius:12px;width:256px;box-shadow:0 4px 24px #0002}button{background:#155bc4;color:white;border:0;border-radius:6px;padding:7px 10px;margin:8px 5px 0 0;cursor:pointer}button:disabled{opacity:.5}p{margin:5px 0}</style><section><b>编程话题 · <span></span></b><p></p><div></div></section>'
const message = str => ui.querySelector("p").textContent = str
const buttons = ui.querySelector("div")

function button(label, run) {
    const b = document.createElement("button")
    b.textContent = label
    b.onclick = async () => {
        b.disabled = true
        try { await run() }
        catch (e) { message("未保存，请刷新后再试。" + e.message) }
        finally { b.disabled = false }
    }
    buttons.append(b)
}

async function collectLinks() {
    const {ids} = await storage.get({ids:[]})
    const links = new Set(ids)
    for (let i = 0; i < 12; i++) {
        for (const a of all('main a[href*="/question/"]')) {
            const id = a.pathname.match(/^\/question\/(\d+)/)?.[1]
            if (id && a.origin === location.origin) links.add(id)
        }
        message("已找到 " + links.size + " 个不同的问题")
        if (links.size >= 40) break
        window.scrollTo(0, document.body.scrollHeight)
        await wait(1800)
    }
    await storage.set({ids:[...links]})
    await render()
}

async function readQuestion(id) {
    const title = text(document.querySelector("h1"))
    if (!title || !document.querySelector(".AnswerItem")) {
        message("请先确认题目和回答已正常显示，再点读取本题。")
        return
    }
    document.querySelector(".QuestionRichText-more")?.click()
    await wait(450)
    const content = text(document.querySelector(".QuestionHeader-detail .RichText, .QuestionRichText .RichText"))
    const answers = new Set()
    for (let i = 0; i < 8; i++) {
        const items = all(".AnswerItem")
        for (const item of items) {
            const expand = item.querySelector(".ContentItem-expandButton")
            if (expand && expand.offsetHeight) {
                expand.click()
                await wait(450)
            }
            const answer = text(item.querySelector(".RichContent-inner"))
            if (answer && !answer.endsWith("阅读全文")) answers.add(answer)
            if (answers.size === 10) break
        }
        message("已读取 " + answers.size + " / 10 条回答")
        if (answers.size === 10) break
        items.at(-1)?.scrollIntoView({block:"end"})
        window.scrollBy(0, 500)
        await wait(1800)
    }

    if (id !== questionId() || answers.size < 10) {
        message("未收齐十条。可手动展开更多回答后重读，或跳过本题。")
        return
    }
    const {data} = await storage.get({data:{}})
    if (Object.keys(data).length < 20 && !Object.values(data).some(q => q.title === title)) {
        data[id] = {title, content, answers:[...answers]}
        await storage.set({data})
    }
    await render()
}

function download(data) {
    const rows = [["问题名", "问题具体内容", "回答信息"]]
    for (const q of Object.values(data)) {
        for (const a of q.answers) rows.push([q.title, q.content, a])
    }
    const quote = str => '"' + str.replaceAll('"', '""') + '"'
    const csv = rows.map(row => row.map(quote).join(",")).join("\r\n")
    const a = document.createElement("a")
    a.href = URL.createObjectURL(new Blob(["\ufeff", csv], {type:"text/csv;charset=utf-8"}))
    a.download = "zhihu.csv"
    a.click()
    setTimeout(() => URL.revokeObjectURL(a.href), 3000)
}

async function render() {
    const {ids, data} = await storage.get({ids:[], data:{}})
    const id = questionId()
    const count = Object.keys(data).length
    if (!location.pathname.startsWith(topic) && !ids.includes(id)) return
    document.body.append(box)
    ui.querySelector("span").textContent = count + " / 20 题"
    buttons.replaceChildren()
    if (count === 20) {
        message("已收齐 200 条回答，请导出。")
    } else {
        if (!id) {
            message(ids.length ? "已收集 " + ids.length + " 个问题链接。" : "请先收集当前话题的问题链接。")
            button("收集链接", collectLinks)
        } else if (!data[id]) {
            message("页面显示回答后，点击读取本题。")
            button("读取本题", () => readQuestion(id))
        } else message("本题已保存。")

        const index = ids.indexOf(id)
        const next = ids.slice(index+1).find(n => !data[n])
        if (next) button(!id ? "打开问题" : data[id] ? "下一题" : "跳过", () => {
            location.href = "/question/" + next
        })
        else if (id) button("回话题页", () => location.href = topic)
    }
    if (count) button("导出 CSV", () => download(data))
}
render()
