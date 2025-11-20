import tkinter as tk
from tkinter import messagebox
import requests

class GUIBuscarSede(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Buscar Sede por Nombre")
        self.geometry("400x250")
        self.configure(bg="white")

        tk.Label(self, text="Nombre de la sede:", bg="white", font=("Arial", 12)).pack(pady=10)
        self.nombre_entry = tk.Entry(self, font=("Arial", 12))
        self.nombre_entry.pack()

        tk.Button(self, text="Buscar", command=self.buscar_sede, bg="#007acc", fg="white", font=("Arial", 11)).pack(pady=10)

        self.result_label = tk.Label(self, text="", bg="white", font=("Arial", 12), justify="left")
        self.result_label.pack(pady=10)

    def buscar_sede(self):
        nombre = self.nombre_entry.get()
        if not nombre:
            messagebox.showwarning("Campo vacío", "Por favor ingresa el nombre de la sede.")
            return

        try:
            response = requests.get("http://localhost:8092/api/sedes/buscar_por_nombre", params={"nombre": nombre})
            if response.status_code == 200:
                sede = response.json()
                resultado = f" Dirección: {sede.get('direccion', '')}\n Teléfono: {sede.get('telefono', '')}"
                self.result_label.config(text=resultado)
            else:
                self.result_label.config(text="")
                messagebox.showinfo("No encontrado", "No se encontró ninguna sede con ese nombre.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")
