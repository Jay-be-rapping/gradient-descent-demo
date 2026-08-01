import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 定义函数 f(x,y) = x² + y²
def f(x, y):
    return x**2 + y**2

# 梯度下降：从 (1,1) 开始，一步步滚向最低点
x, y = 1.0, 1.0
learning_rate = 0.1
iterations = 30
path = [(x, y)]

for _ in range(iterations):
    grad_x = 2 * x
    grad_y = 2 * y
    x = x - learning_rate * grad_x
    y = y - learning_rate * grad_y
    path.append((x, y))

# 生成3D曲面数据
X = np.linspace(-1.5, 1.5, 100)
Y = np.linspace(-1.5, 1.5, 100)
X, Y = np.meshgrid(X, Y)
Z = f(X, Y)

# 画图
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, alpha=0.6, cmap='viridis')

# 把路径转换成数组，画在曲面上
path = np.array(path)
ax.plot(path[:,0], path[:,1], f(path[:,0], path[:,1]), 'r.-', markersize=10, linewidth=2)

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('f(x,y)')
plt.show()
