import tkinter as tk
from tkinter import messagebox
import requests

API_BASE = "http://localhost:8091/api/jugadores/evento"

class GUIListarJugadoresPorEvento(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Listar Jugadores por Evento")
        self.geometry("700x550")
        self.configure(bg="white")
        self.resizable(False, False)

        try:
            self.img = tk.PhotoImage(file="images/player.png")
            self.label_img = tk.Label(self, image=self.img, bg="white")
            self.label_img.place(x=50, y=10, width=80, height=80)
        except Exception as e:
            print("Imagen no encontrada:", e)

        tk.Label(self, text="LISTAR JUGADORES POR EVENTO", font=("Verdana", 18, "bold"), bg="white").place(x=160, y=35)
        self.crear_formulario()

    def crear_formulario(self):
        tk.Label(self, text="ID Evento:", font=("Verdana", 11), bg="white").place(x=50, y=120)
        self.txtEventoId = tk.Entry(self, font=("Verdana", 11))
        self.txtEventoId.place(x=220, y=120, width=280)

        tk.Button(self, text="Listar", font=("Verdana", 11, "bold"), command=self.listar_jugadores).place(x=150, y=180, width=100)
        tk.Button(self, text="Cerrar", font=("Verdana", 11, "bold"), command=self.destroy).place(x=330, y=180, width=100)

        self.txtResultados = tk.Text(self, font=("Verdana", 10), wrap="word")
        self.txtResultados.place(x=50, y=240, width=600, height=250)

    def listar_jugadores(self):
        evento_id = self.txtEventoId.get().strip()
        if not evento_id.isdigit():
            messagebox.showwarning("Validación", "Ingresa un ID de evento válido.")
            return

        try:
            auth = ("admin", "admin")
            headers = {"Accept": "application/json"}

            resp = requests.get(f"{API_BASE}/{evento_id}", auth=auth, headers=headers)

            if resp.status_code == 200:
                jugadores = resp.json()
                self.txtResultados.delete("1.0", tk.END)

                if not jugadores:
                    self.txtResultados.insert(tk.END, "No hay jugadores registrados para este evento.")
                    return

                for j in jugadores:
                    texto = (
                        f"ID: {j.get('id', '')}\n"
                        f"Nombre: {j.get('nombre', '')}\n"
                        f"Edad: {j.get('edad', '')}\n"
                        f"Altura: {j.get('altura', '')} m\n"
                        f"Peso: {j.get('peso', '')} kg\n"
                        f"Equipo: {j.get('equipo', '')}\n"
                        f"-----------------------------\n"
                    )
                    self.txtResultados.insert(tk.END, texto)
            else:
                messagebox.showerror("Error", f"No se encuentra el jugador")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")

