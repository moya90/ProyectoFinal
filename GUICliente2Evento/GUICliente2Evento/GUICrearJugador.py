import tkinter as tk
from tkinter import messagebox
import requests

API_BASE = "http://localhost:8091/api/jugadores/crearjugador"

class GUICrearJugador(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Crear Jugador")
        self.geometry("580x500")
        self.configure(bg="white")
        self.resizable(False, False)

        try:
            self.img = tk.PhotoImage(file="images/player.png")  
            self.label_img = tk.Label(self, image=self.img, bg="white")
            self.label_img.place(x=50, y=10, width=80, height=80)
        except Exception as e:
            print("Imagen no encontrada:", e)

        tk.Label(self, text="CREAR JUGADOR", font=("Verdana", 18, "bold"), bg="white").place(x=180, y=35)
        self.crear_formulario()

    def crear_formulario(self):
        labels = ["Nombre:", "Edad:", "Altura (m):", "Peso (kg):", "Equipo de Fútbol:", "ID Evento:"]
        self.entries = {}

        for i, text in enumerate(labels):
            tk.Label(self, text=text, font=("Verdana", 11), bg="white").place(x=50, y=100 + i * 45)
            entry = tk.Entry(self, font=("Verdana", 11))
            entry.place(x=220, y=100 + i * 45, width=280)
            self.entries[text] = entry

        tk.Button(self, text="Crear", font=("Verdana", 11, "bold"), command=self.crear_jugador).place(x=150, y=420, width=100)
        tk.Button(self, text="Cerrar", font=("Verdana", 11, "bold"), command=self.destroy).place(x=330, y=420, width=100)

    def validar(self):
        try:
            if not all(self.entries[label].get().strip() for label in self.entries):
                raise ValueError("Todos los campos son obligatorios.")

            int(self.entries["Edad:"].get())
            float(self.entries["Altura (m):"].get())
            float(self.entries["Peso (kg):"].get())
            int(self.entries["ID Evento:"].get())

            return True
        except Exception as e:
            messagebox.showwarning("Validación", str(e))
            return False

    def crear_jugador(self):
        

        payload = {
            "nombre": self.entries["Nombre:"].get(),
            "edad": int(self.entries["Edad:"].get()),
            "altura": float(self.entries["Altura (m):"].get()),
            "peso": float(self.entries["Peso (kg):"].get()),
            "equipo": self.entries["Equipo de Fútbol:"].get(),
            "evento": { "idEvento": int(self.entries["ID Evento:"].get()) }
        }

        try:
            auth = ("admin", "admin")
            headers = {"Content-Type": "application/json"}

            resp = requests.post(API_BASE, json=payload, auth=auth, headers=headers)

            if resp.status_code in (200, 201):
                messagebox.showinfo("Éxito", "Jugador creado correctamente.")
                self.limpiar()
            else:
                messagebox.showerror("Error", f"Código: {resp.status_code}\n{resp.text}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")

    def limpiar(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

