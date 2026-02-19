import os 
import tkinter as tk
from tkinter import messagebox

FILE_NAME="tasks.txt"
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME,"r") as f:
        return [line.strip() for line in f.readlines()]
    
def save_tasks():
    with open(FILE_NAME,"w") as f:
        for task in tasks:
            f.write(task + "\n")

def view_tasks():
    listbox.delete(0,tk.END)
    for task in tasks:
        listbox.insert(tk.END, task)

def add_task():
    task = entry.get()
    if task == "":
        messagebox.showwarning("Warning", "enter the task: ")
        return
    tasks.append(task)
    save_tasks()   # FIXED
    entry.delete(0, tk.END)
    view_tasks()


def update_task():
    try:
        index=listbox.curselection()[0]
        new_task=entry.get()
        if new_task == "":
            messagebox.showwarning("Warning", "enter updated task: ")
            return
        tasks[index]=new_task
        save_tasks()
        entry.delete(0, tk.END)
        view_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task to update")

def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        save_tasks()   # FIXED
        view_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task to delete")

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x500")
root.resizable(False, False)

title = tk.Label(root, text="📝 To-Do List Menu", font=("Arial", 18, "bold"))
title.pack(pady=10)


entry = tk.Entry(root, font=("Arial", 12), width=30)
entry.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="1. View Tasks", width=20, command=view_tasks).pack(pady=5)
tk.Button(btn_frame, text="2. Add Task", width=20, command=add_task).pack(pady=5)
tk.Button(btn_frame, text="3. Update Task", width=20, command=update_task).pack(pady=5)
tk.Button(btn_frame, text="4. Delete Task", width=20, command=delete_task).pack(pady=5)
tk.Button(btn_frame, text="5. Exit", width=20, command=exit_app).pack(pady=5)
listbox = tk.Listbox(root, font=("Arial", 12), width=40, height=10)
listbox.pack(pady=10)
tasks = load_tasks()
view_tasks()
root.mainloop()