import numpy as np
import matplotlib
matplotlib.use('TkAgg')  # ✅ 强制使用支持 GUI 的后端
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 🌱 初始化网格
def initialize_grid(rows, cols, seed=None):
    if seed:
        np.random.seed(seed)
    return np.random.choice([0, 1], size=(rows, cols))

# 🔁 更新规则
def update(grid):
    neighbors = sum(np.roll(np.roll(grid, i, 0), j, 1)
                    for i in (-1, 0, 1) for j in (-1, 0, 1)
                    if (i != 0 or j != 0))
    new_grid = ((neighbors == 3) | ((grid == 1) & (neighbors == 2))).astype(int)
    return new_grid

# 🎞️ 动画函数
def animate_game(grid, frames=1000, interval=10):
    fig, ax = plt.subplots()
    img = ax.imshow(grid, cmap='binary')

    def animate(i):
        nonlocal grid
        grid = update(grid)
        img.set_data(grid)
        return [img]

    ani = animation.FuncAnimation(fig, animate, frames=frames, interval=interval, blit=False)
    return ani  # ✅ 返回动画对象以防被回收

# 🚀 主程序入口
if __name__ == "__main__":
    grid = initialize_grid(50, 50, seed=0)
    ani = animate_game(grid)  # ✅ 保留引用，防止动画失效
    plt.show()
