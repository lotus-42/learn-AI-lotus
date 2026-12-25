import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False


def logistic(x, l=1, k=1, x0=0):
    return l / (1 + np.exp(-k * (x - x0)))


x = np.linspace(-10, 10, 1000)
fig, ax = plt.subplots(2, 2, figsize=(10, 7))

ax[0, 0].plot(x, logistic(x), color="blue", label="L=1, k=1, x0=0")
ax[0, 0].set_title("标准 Logistic 函数")

# 每次只改变一个参数
for i in [0.5, 1, 2]:
    ax[0, 1].plot(x, logistic(x, l=i), label=f"L={i}")
    ax[1, 0].plot(x, logistic(x, k=i), label=f"k={i}")

for i in [-3, 0, 3]:
    ax[1, 1].plot(x, logistic(x, x0=i), label=f"x0={i}")

ax[0, 1].set_title("L 越大，曲线的上限越高")
ax[1, 0].set_title("k 为正时，k 越大，曲线越陡")
ax[1, 1].set_title("x0 越大，曲线越靠右")

for a in ax.flat:
    a.set(xlabel="x", ylabel="f(x)")
    a.legend()
    a.grid(alpha=0.3)

plt.tight_layout()
plt.show()
