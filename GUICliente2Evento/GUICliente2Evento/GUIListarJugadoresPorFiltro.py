import tkinter as tk
from tkinter import messagebox
import requests

API_BASE = "http://localhost:8091/api/jugadores/filtrar"

class GUIListarJugadoresPorFiltro(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Filtrar Jugadores")
        self.geometry("700x550")
        self.configure(bg="white")
        self.resizable(False, False)

        try:
            self.img = tk.PhotoImage(file="images/player.png")
            self.label_img = tk.Label(self, image=self.img, bg="white")
            self.label_img.place(x=50, y=10, width=80, height=80)
        except Exception as e:
            print("Imagen no encontrada:", e)

        tk.Label(self, text="FILTRAR JUGADORES", font=("Verdana", 18, "bold"), bg="white").place(x=220, y=35)
        self.crear_formulario()

    def crear_formulario(self):
        filtros = ["Nombre:", "Equipo:"]
        self.entries = {}

        for i, text in enumerate(filtros):
            tk.Label(self, text=text, font=("Verdana", 11), bg="white").place(x=50, y=120 + i * 45)
            entry = tk.Entry(self, font=("Verdana", 11))
            entry.place(x=220, y=120 + i * 45, width=280)
            self.entries[text] = entry

        tk.Button(self, text="Listar", font=("Verdana", 11, "bold"), command=self.buscar_jugadores).place(x=150, y=220, width=100)
        tk.Button(self, text="Cerrar", font=("Verdana", 11, "bold"), command=self.destroy).place(x=330, y=220, width=100)

        self.txtResultados = tk.Text(self, font=("Verdana", 10), wrap="word")
        self.txtResultados.place(x=50, y=270, width=600, height=250)

    def buscar_jugadores(self):
        payload = {
            "nombre": self.entries["Nombre:"].get().strip(),
            "equipo": self.entries["Equipo:"].get().strip()
        }

        filtros = {k: v for k, v in payload.items() if v}

        if not filtros:
            messagebox.showwarning("Validación", "Ingresa al menos el nombre o el equipo.")
            return

        try:
            auth = ("admin", "admin")
            headers = {"Accept": "application/json"}

            resp = requests.post(API_BASE, json=filtros, auth=auth, headers=headers)

            self.txtResultados.delete("1.0", tk.END)

            if resp.status_code == 200:
                jugadores = resp.json()

                if not jugadores:
                    self.txtResultados.insert(tk.END, "No se encontraron jugadores con esos filtros.")
                    return

                for j in jugadores:
                    texto = (
                        f"ID: {j.get('idJugador', '')}\n"
                        f"Nombre: {j.get('nombre', '')}\n"
                        f"Edad: {j.get('edad', '')}\n"
                        f"Altura: {j.get('altura', '')} m\n"
                        f"Peso: {j.get('peso', '')} kg\n"
                        f"Equipo: {j.get('equipo', '')}\n"
                        f"-----------------------------\n"
                    )
                    self.txtResultados.insert(tk.END, texto)
            elif resp.status_code == 204:
                self.txtResultados.insert(tk.END, "No se encontraron jugadores con esos filtros.")
            else:
                messagebox.showerror("Error", f"Código: {resp.status_code}\n{resp.text}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")


