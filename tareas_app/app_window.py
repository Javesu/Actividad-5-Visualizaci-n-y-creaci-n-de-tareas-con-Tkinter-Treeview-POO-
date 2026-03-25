import tkinter as tk
from tkinter import ttk
from service.task_service import TaskService


class AppWindow(tk.Tk):

    def __init__(self, task_service: TaskService) -> None:
        super().__init__()

        self._task_service = task_service

        self.title("Gestor de tareas")
        self.geometry("500x500")
        self.resizable(False, False)

        self.create_widgets()
        self.load_tasks()

    def create_widgets(self):

        label = tk.Label(self, text="Registro de tareas")
        label.pack()

        # -------- INPUT TITULO --------
        label_title = tk.Label(self, text="Título de la tarea:")
        label_title.pack()

        self.title_input = tk.Entry(self)
        self.title_input.pack()

        # -------- INPUT DESCRIPCION --------
        label_desc = tk.Label(self, text="Descripción:")
        label_desc.pack()

        self.desc_input = tk.Entry(self)
        self.desc_input.pack()

        # -------- BOTON --------
        button = tk.Button(self, text="Crear tarea", command=self.create_task)
        button.pack()

        # -------- TABLA --------
        self.tree = ttk.Treeview(self, columns=("col1", "col2", "col3"))

        self.tree.column("#0", width=0)
        self.tree.column("col1", width=50, anchor="center")
        self.tree.column("col2", width=150, anchor="center")
        self.tree.column("col3", width=200, anchor="center")

        self.tree.heading("#0", text="")
        self.tree.heading("col1", text="ID")
        self.tree.heading("col2", text="Título")
        self.tree.heading("col3", text="Descripción")

        self.tree.pack(pady=20)

    # -------- CARGAR TODAS LAS TAREAS --------
    def load_tasks(self):
        tasks = self._task_service.get_all_task()

        for task in tasks:
            self.tree.insert(
                "", "end",
                values=(task.id, task.title, task.description)
            )

    # -------- CREAR TAREA --------
    def create_task(self):

        title = self.title_input.get()
        description = self.desc_input.get()

        # llamar al service
        self._task_service.create_task(title, description)

        # refrescar tabla
        self.refresh_table()

        # limpiar inputs
        self.clear_inputs()

    # -------- REFRESCAR TABLA --------
    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.load_tasks()

    # -------- LIMPIAR INPUTS --------
    def clear_inputs(self):
        self.title_input.delete(0, "end")
        self.desc_input.delete(0, "end")