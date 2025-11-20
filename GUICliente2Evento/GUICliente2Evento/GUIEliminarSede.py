import tkinter as tk
from tkinter import messagebox
import requests

class GUIEliminarSede(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Eliminar Sede por Nombre")
        self.geometry("400x200")
        self.configure(bg="white")

        tk.Label(self, text="Nombre de la sede a eliminar:", bg="white", font=("Arial", 12)).pack(pady=10)
        self.nombre_entry = tk.Entry(self, font=("Arial", 12))
        self.nombre_entry.pack()

        tk.Button(self, text="Eliminar", command=self.eliminar_sede, bg="#cc0000", fg="white", font=("Arial", 11)).pack(pady=10)

    def eliminar_sede(self):
        nombre = self.nombre_entry.get()
        if not nombre:
            messagebox.showwarning("Campo vacío", "Por favor ingresa el nombre de la sede.")
            return

        try:
            response = requests.delete("http://localhost:8092/api/sedes/eliminar_por_nombre", params={"nombre": nombre})
            if response.status_code == 204:
                messagebox.showinfo("Éxito", "Sede eliminada correctamente.")
                self.destroy()
            elif response.status_code == 404:
                messagebox.showinfo("No encontrado", "No se encontró ninguna sede con ese nombre.")
            else:
                messagebox.showerror("Error", f"No se pudo eliminar la sede (código {response.status_code})")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")