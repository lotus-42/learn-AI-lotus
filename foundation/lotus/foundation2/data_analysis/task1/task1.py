from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR.parent.parent / "crawler" / "task1" / "notice.csv"
COURSE_FILE = BASE_DIR / "course.csv"
IMAGE_DIR = BASE_DIR / "images"

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False
IMAGE_DIR.mkdir(exist_ok=True)

data = pd.read_csv(INPUT_FILE, parse_dates=["日期"])
print(f'共{len(data)}条通知，日期从{data["日期"].min().date()}到{data["日期"].max().date()}')
print(data[["通知人", "标题", "日期"]].head())

# 各通知人发布的全部通知数量及占比
poster = data["通知人"].value_counts().to_frame("通知数")
poster["占比"] = (poster["通知数"] / len(data)).map("{:.1%}".format)
print("\n各通知人发布数量：")
print(poster)

# 标题含“课程调整”的通知
course = data[data["标题"].str.contains("课程调整")]
course.to_csv(COURSE_FILE, index=False, encoding="utf-8-sig")
print(f"\n共{len(course)}条课程调整通知，完整正文已保存到course.csv")
print(course[["日期", "标题"]].sort_values("日期"))
print("\n最新一条课程调整通知的正文：")
print(course.iloc[0]["正文"])

month = course["日期"].dt.month.value_counts().reindex(range(1, 13), fill_value=0)
ax = month.plot.bar(figsize=(8, 3), rot=0, color="steelblue")
ax.set_xlabel("通知发布月份")
ax.set_ylabel("通知数（条）")
ax.set_title("各月发布的课程调整通知数")
ax.figure.tight_layout()
ax.figure.savefig(IMAGE_DIR / "course_adjustments_by_month.png", dpi=150)
plt.close(ax.figure)

# 一条通知可能有多个附件，拆开后按通知人统计每次下载
attach = data[["通知人", "下载次数"]].dropna().copy()
attach["下载次数"] = attach["下载次数"].str.split(" | ", regex=False)
attach = attach.explode("下载次数")
attach["下载次数"] = attach["下载次数"].astype(int)

result = attach.groupby("通知人")["下载次数"].agg(["count", "sum", "mean", "median"])
result.columns = ["附件数", "总下载次数", "平均下载次数", "下载次数中位数"]
result = result.sort_values("平均下载次数", ascending=False)
print("\n各通知人的附件下载情况：")
print(result.round(1))

ax = result[["平均下载次数", "下载次数中位数"]].plot.bar(figsize=(9, 4), rot=0)
ax.set_ylabel("下载次数（次）")
ax.set_title("不同通知人发布的附件下载情况")
ax.figure.tight_layout()
ax.figure.savefig(IMAGE_DIR / "attachment_downloads_by_notifier.png", dpi=150)
plt.close(ax.figure)

# 每天的通知数量及发布高峰
daily = data.set_index("日期").resample("D").size()
print("\n单日通知数最多的日期：")
print(daily[daily == daily.max()])

ax = daily.plot(figsize=(10, 3), linewidth=0.8, title="每天的通知数")
ax.set_ylabel("通知数（条）")
ax.figure.tight_layout()
ax.figure.savefig(IMAGE_DIR / "daily_notifications.png", dpi=150)
plt.close(ax.figure)

average = daily.groupby(daily.index.month).mean()
ax = average.plot.bar(figsize=(8, 3), rot=0, color="teal")
ax.set_xlabel("月份")
ax.set_ylabel("平均每天的通知数（条）")
ax.figure.tight_layout()
ax.figure.savefig(IMAGE_DIR / "average_daily_notifications_by_month.png", dpi=150)
plt.close(ax.figure)

# 自由探索：工作日与周末的通知发布差异
week = daily.groupby(daily.index.dayofweek >= 5).agg(["size", "sum", "mean"])
week.index = ["周一到周五", "周六和周日"]
week.columns = ["天数", "通知总数", "平均每天通知数"]
print("\n工作日与周末的通知发布情况：")
print(week.round(2))
