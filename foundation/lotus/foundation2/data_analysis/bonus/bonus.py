import numpy as np
import matplotlib.pyplot as plt

grayscale_image = np.random.randint(0, 256, size=(200, 300))
color_image = np.stack([grayscale_image] * 3, axis=2)

# 复古滤镜
sepia_matrix = np.array([
    [0.393, 0.769, 0.189],
    [0.349, 0.686, 0.168],
    [0.272, 0.534, 0.131]
])
sepia = np.clip(color_image @ sepia_matrix.T, 0, 255).astype(np.uint8)

# 对复古图处理
r, g, b = sepia[:, :, 0], sepia[:, :, 1], sepia[:, :, 2]
light = (0.299 * r + 0.587 * g + 0.114 * b)[:, :, np.newaxis]
alpha = 1.5
saturated = np.clip(light + alpha * (sepia - light), 0, 255).astype(np.uint8)

# 左边从黑色到原图，右边从原图到白色
border = color_image.copy()
weight = np.linspace(0, 1, 20).reshape(1, 20, 1)
border[:, :20] = color_image[:, :20] * weight
border[:, -20:] = color_image[:, -20:] * (1 - weight) + 255 * weight

fig, ax = plt.subplots(2, 2, figsize=(9, 6))
for a, img, title in zip(ax.flat, [color_image, sepia, saturated, border],
                         ["Original", "Sepia", "Sepia + saturation", "Border"]):
    a.imshow(img)
    a.set_title(title)
    a.axis("off")

plt.tight_layout()
plt.show()
