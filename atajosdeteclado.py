import tkinter as tk
from tkinter import messagebox

# Este Programa permite añadir, completar y eliminar tareas
# utilizando tanto botones como atajos de teclado como lo vamos a ir observando

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Tareas")
        self.root.geometry("500x400")
        self.root.configure(bg="#f4f4f4")

        # Vamos a ir indicando paso a paso todo lo que vamos a realizar
        # Entrada de nueva tarea
        self.task_entry = tk.Entry(root, width=40, font=("Arial", 12))
        self.task_entry.pack(pady=10)
        self.task_entry.focus()

        # Botones
        button_frame = tk.Frame(root, bg="#f4f4f4")
        button_frame.pack()

        self.add_button = tk.Button(button_frame, text="Añadir Tarea", command=self.add_task)
        self.add_button.grid(row=0, column=0, padx=5)

        self.complete_button = tk.Button(button_frame, text="Completar", command=self.complete_task)
        self.complete_button.grid(row=0, column=1, padx=5)

        self.delete_button = tk.Button(button_frame, text="Eliminar", command=self.delete_task)
        self.delete_button.grid(row=0, column=2, padx=5)

        # Lista de Tareas
        self.task_listbox = tk.Listbox(root, width=50, height=15, font=("Arial", 12))
        self.task_listbox.pack(pady=10)

        # Atajos de Teclado
        self.root.bind("<Return>", lambda event: self.add_task())      # Enter -> Añadir
        self.root.bind("<c>", lambda event: self.complete_task())      # C -> Completar
        self.root.bind("<d>", lambda event: self.delete_task())        # D -> Eliminar
        self.root.bind("<Delete>", lambda event: self.delete_task())   # Delete -> Eliminar
        self.root.bind("<Escape>", lambda event: self.exit_app())      # Escape -> Salir

    def add_task(self):
        """Añade una nueva tarea a la lista."""
        task = self.task_entry.get().strip()
        if task != "":
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Advertencia", "No puedes añadir una tarea vacía.")

    def complete_task(self):
        """Marca la tarea seleccionada como completada con feedback visual."""
        try:
            index = self.task_listbox.curselection()[0]
            task = self.task_listbox.get(index)

            # Si ya está completada la tarea, no la marca dos veces
            if task.startswith("[✔] "):
                messagebox.showinfo("Info", "La tarea ya está completada.")
            else:
                self.task_listbox.delete(index)
                self.task_listbox.insert(index, "[✔] " + task)
        except IndexError:
            messagebox.showwarning("Advertencia", "Selecciona una tarea para completar.")

    def delete_task(self):
        """Elimina la tarea seleccionada de la lista."""
        try:
            index = self.task_listbox.curselection()[0]
            self.task_listbox.delete(index)
        except IndexError:
            messagebox.showwarning("Advertencia", "Selecciona una tarea para eliminar.")

    def exit_app(self):
        """Cierra la aplicación."""
        self.root.quit()


# Programa Principal
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()