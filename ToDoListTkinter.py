import tkinter as tk
from tkinter import messagebox, simpledialog

# Lista de tarefas
tasks = [
    {"task": "Study Python", "Done": False},
    {"task": "Go to gym", "Done": True}
]

# Atualiza a lista na tela
def update_list():
    task_list.delete(0, tk.END)

    for item in tasks:
        status = "✓" if item["Done"] else "✗"
        task_list.insert(tk.END, f"[{status}] {item['task']}")

# Adicionar tarefa
def add_task():
    new_task = simpledialog.askstring("New Task", "Enter the task:")

    if new_task:
        tasks.append({
            "task": new_task,
            "Done": False
        })
        update_list()

# Completar tarefa
def complete_task():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Select a task first!"
        )
        return

    index = selected[0]
    tasks[index]["Done"] = True

    update_list()

# Deletar tarefa
def delete_task():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Select a task first!"
        )
        return

    index = selected[0]
    tasks.pop(index)

    update_list()

# Janela principal
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x300")

# Lista de tarefas
task_list = tk.Listbox(root, width=50, height=10)
task_list.pack(pady=10)

# Botões
btn_add = tk.Button(root, text="Add Task", command=add_task)
btn_add.pack(pady=2)

btn_complete = tk.Button(
    root,
    text="Complete Task",
    command=complete_task
)
btn_complete.pack(pady=2)

btn_delete = tk.Button(
    root,
    text="Delete Task",
    command=delete_task
)
btn_delete.pack(pady=2)

btn_exit = tk.Button(
    root,
    text="Exit",
    command=root.destroy
)
btn_exit.pack(pady=2)

update_list()

root.mainloop()
