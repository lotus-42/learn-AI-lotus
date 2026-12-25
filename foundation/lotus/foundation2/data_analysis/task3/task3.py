import numpy as np

# 3.1 矩阵操作
data_matrix = np.arange(100).reshape(10, 10)
print("中心的4×4子矩阵：")
print(data_matrix[3:7, 3:7])

data_matrix[data_matrix > 75] = 0
# 整数数组不能直接原地乘小数，先转成浮点数
data_matrix = data_matrix.astype(float)
data_matrix *= 0.8

row, col = np.unravel_index(np.argmax(data_matrix), data_matrix.shape)
print(f"最大值为{data_matrix[row, col]}，位置为({row}, {col})")

# 3.2 计算两组点之间的距离
points_A = np.random.randint(0, 101, size=(5, 2))
points_B = np.random.randint(0, 101, size=(8, 2))

# (5, 1, 2)和(8, 2)相减，得到每一对点的横纵坐标差
diff = points_A[:, np.newaxis, :] - points_B
distance_matrix = np.sqrt(np.sum(diff ** 2, axis=2))
print("距离矩阵：")
print(distance_matrix)

min_distance = np.min(distance_matrix, axis=1)
index = np.where(np.any(distance_matrix < 20, axis=0))[0]
print("A中每个点到B的最小距离：", min_distance)
print("B中与A至少一个点距离小于20的点的索引：", index)
