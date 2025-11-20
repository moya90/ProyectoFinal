import tkinter as tk
from tkinter import messagebox
import requests

class GUICrearSede(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Crear Sede")
        self.geometry("600x300")
        self.configure(bg="white")

        tk.Label(self, text="Nombre:", bg="white").pack()
        self.nombre_entry = tk.Entry(self)
        self.nombre_entry.pack()

        tk.Label(self, text="Dirección:", bg="white").pack()
        self.direccion_entry = tk.Entry(self)
        self.direccion_entry.pack()

        tk.Label(self, text="Teléfono:", bg="white").pack()
        self.telefono_entry = tk.Entry(self)
        self.telefono_entry.pack()

        tk.Button(self, text="Guardar", command=self.guardar_sede).pack(pady=10)

    def guardar_sede(self):
        data = {
            "nombre": self.nombre_entry.get(),
            "direccion": self.direccion_entry.get(),
            "telefono": self.telefono_entry.get()
        }
        response = requests.post("http://localhost:8092/api/sedes/crear_sede", json=data)
        if response.status_code in [200, 201]:
            messagebox.showinfo("Éxito", "Sede creada correctamente")
            self.destroy()
        else:
            messagebox.showerror("Error", "No se pudo crear la sede")
