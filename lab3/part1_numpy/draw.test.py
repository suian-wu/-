"""

import matplotlib.pyplot as plt
import numpy as np
plt.plot()
#plt.imshow([[2,5],[3,6]])
x=np.linspace(0,10,1000)
y=1/x
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.grid(True)
plt.plot(x,y,label="sin(x)",color="blue",linewidth=2)
plt.show()
"""
'''

import numpy as np
import matplotlib.pyplot as plt
import matplotlib

# 创建一个 10x10 的随机数组
data = np.random.rand(10, 10)

# 显示图像
matplotlib.use('TkAgg')
plt.imshow(data, cmap='binary')  # 使用 viridis 色图
#plt.colorbar()  # 显示颜色条
plt.title("随机热力图")
plt.show()
'''
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib
matplotlib.use('TkAgg')
# 初始化图像
fig, ax = plt.subplots()
point, = ax.plot([], [], 'bD--')  # 红色圆点
ax.set_xlim(0, 10)
ax.set_ylim(1, 100)

# 数据准备
x_vals = np.linspace(0, 10, 100)
y_vals = np.exp(x_vals)

# 初始化函数
def init():
    point.set_data([], [])
    return point,

# 每帧更新函数
def update(frame):
    point.set_data([x_vals[frame]], [y_vals[frame]])
    return point,

# 创建动画
ani = animation.FuncAnimation(fig, update, frames=len(x_vals),
                              init_func=init, interval=10, blit=True)

plt.title("111")
plt.show()
