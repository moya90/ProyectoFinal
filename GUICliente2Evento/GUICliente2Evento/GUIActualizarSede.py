import tkinter as tk
from tkinter import messagebox
import requests

class GUIActualizarSede(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Actualizar Sede por Nombre")
        self.geometry("400x350")
        self.configure(bg="white")

        self.id_sede = None  # Se guarda tras buscar por nombre

        # Campo para buscar por nombre
        tk.Label(self, text="Nombre de la sede:", bg="white", font=("Arial", 12)).pack(pady=10)
        self.nombre_entry = tk.Entry(self, font=("Arial", 12))
        self.nombre_entry.pack()

        tk.Button(self, text="Buscar", command=self.buscar_sede, bg="#007acc", fg="white", font=("Arial", 11)).pack(pady=10)

        # Campos editables
        tk.Label(self, text="Dirección:", bg="white", font=("Arial", 12)).pack(pady=(10, 0))
        self.direccion_entry = tk.Entry(self, font=("Arial", 12))
        self.direccion_entry.pack()

        tk.Label(self, text="Teléfono:", bg="white", font=("Arial", 12)).pack(pady=(10, 0))
        self.telefono_entry = tk.Entry(self, font=("Arial", 12))
        self.telefono_entry.pack()

        tk.Button(self, text="Actualizar", command=self.actualizar_sede, bg="#4CAF50", fg="white", font=("Arial", 11)).pack(pady=20)

    def buscar_sede(self):
        nombre = self.nombre_entry.get()
        if not nombre:
            messagebox.showwarning("Campo vacío", "Por favor ingresa el nombre de la sede.")
            return

        try:
            response = requests.get("http://localhost:8092/api/sedes/buscar_por_nombre", params={"nombre": nombre})
            if response.status_code == 200:
                sede = response.json()
                self.id_sede = sede.get("id")  # Guardamos el ID para actualizar

                self.direccion_entry.delete(0, tk.END)
                self.direccion_entry.insert(0, sede.get("direccion", ""))

                self.telefono_entry.delete(0, tk.END)
                self.telefono_entry.insert(0, sede.get("telefono", ""))
            else:
                self.id_sede = None
                self.direccion_entry.delete(0, tk.END)
                self.telefono_entry.delete(0, tk.END)
                messagebox.showinfo("No encontrado", "No se encontró ninguna sede con ese nombre.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")

    def actualizar_sede(self):
        if not self.id_sede:
            messagebox.showwarning("Sin búsqueda", "Primero busca una sede por nombre.")
            return

        direccion = self.direccion_entry.get()
        telefono = self.telefono_entry.get()

        if not direccion or not telefono:
            messagebox.showwarning("Campos incompletos", "Por favor completa dirección y teléfono.")
            return

        data = {
            "nombre": self.nombre_entry.get(),
            "direccion": direccion,
            "telefono": telefono
        }

        url = f"http://localhost:8092/api/sedes/actualizar/{self.id_sede}"
        try:
            response = requests.put(url, json=data)
            if response.status_code == 200:
                messagebox.showinfo("Éxito", "Sede actualizada correctamente.")
                self.destroy()
            else:
                messagebox.showerror("Error", f"No se pudo actualizar la sede. Código: {response.status_code}")
        except Exception as e:
            messagebox.showerror("Error de conexión", str(e))
