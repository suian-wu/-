import ttkbootstrap as ttk
from ttkbootstrap.constants import *

def check_palindrome():
    text = entry.get().replace(" ", "")
    result = "✅ 是回文联！" if text == text[::-1] else "❌ 不是回文联。"
    result_label.config(text=result)

root = ttk.Window(title="敏熙的回文联工具", themename="darkly", size=(400, 200))
ttk.Label(root, text="请输入一句话：", font=("微软雅黑", 12)).pack(pady=10)
entry = ttk.Entry(root, width=30)
entry.pack()
ttk.Button(root, text="检查", command=check_palindrome, bootstyle=SUCCESS).pack(pady=10)
result_label = ttk.Label(root, text="", font=("微软雅黑", 14))
result_label.pack(pady=10)
root.mainloop()
