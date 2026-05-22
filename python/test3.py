import tkinter as tk
from tkinter import messagebox

# 1. 导入 tkinter 模块
# 2. 创建 GUI 主窗体
root = tk.Tk()
root.title("tkinter 示例")
root.geometry("300x200")

# 3. 添加人机交互控件并编写相应的函数
def on_click():
    name = entry.get()
    if name:
        messagebox.showinfo("问候", f"你好，{name}！")
    else:
        messagebox.showwarning("提示", "请输入名字")

label = tk.Label(root, text="请输入你的名字：")
label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=5)

button = tk.Button(root, text="点击问候", command=on_click)
button.pack(pady=10)

# 4. 在主事件循环中等待用户触发事件响应
root.mainloop()
