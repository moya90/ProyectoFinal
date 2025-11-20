import tkinter as tk
from tkinter import messagebox
import requests

API_BASE = "http://localhost:8091/api/jugadores"

class GUIBuscarJugador(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Buscar Jugador por Evento")
        self.geometry("580x550")
        self.configure(bg="white")
        self.resizable(False, False)

        try:
            self.img = tk.PhotoImage(file="images/player.png")
            self.label_img = tk.Label(self, image=self.img, bg="white")
            self.label_img.place(x=50, y=10, width=80, height=80)
        except Exception as e:
            print("Imagen no encontrada:", e)

        tk.Label(self, text="BUSCAR JUGADOR POR EVENTO", font=("Verdana", 18, "bold"), bg="white").place(x=120, y=35)
        self.crear_formulario()

    def crear_formulario(self):
        # Campo para buscar por ID de evento
        tk.Label(self, text="ID Evento:", font=("Verdana", 11), bg="white").place(x=50, y=100)
        self.txtId = tk.Entry(self, font=("Verdana", 11))
        self.txtId.place(x=220, y=100, width=280)

        tk.Button(self, text="Buscar", font=("Verdana", 11, "bold"), command=self.buscar_jugador).place(x=150, y=150, width=100)
        tk.Button(self, text="Cerrar", font=("Verdana", 11, "bold"), command=self.destroy).place(x=330, y=150, width=100)

        # Campos informativos
        labels = ["Nombre:", "Edad:", "Altura (m):", "Peso (kg):", "Equipo de Fútbol:", "ID Evento:"]
        self.info_labels = {}

        for i, text in enumerate(labels):
            tk.Label(self, text=text, font=("Verdana", 11), bg="white").place(x=50, y=200 + i * 45)
            lbl = tk.Label(self, text="", font=("Verdana", 11), bg="white", anchor="w")
            lbl.place(x=220, y=200 + i * 45, width=280)
            self.info_labels[text] = lbl

    def buscar_jugador(self):
        evento_id = self.txtId.get().strip()
        if not evento_id.isdigit():
            messagebox.showwarning("Validación", "Ingresa un ID de evento válido.")
            return

        try:
            auth = ("admin", "admin")
            headers = {"Accept": "application/json"}

            resp = requests.get(f"{API_BASE}/evento/{evento_id}", auth=auth, headers=headers)

            if resp.status_code == 200:
                jugadores = resp.json()
                if jugadores:
                    jugador = jugadores[0]  # Muestra el primero
                    self.info_labels["Nombre:"].config(text=jugador.get("nombre", ""))
                    self.info_labels["Edad:"].config(text=jugador.get("edad", ""))
                    self.info_labels["Altura (m):"].config(text=jugador.get("altura", ""))
                    self.info_labels["Peso (kg):"].config(text=jugador.get("peso", ""))
                    self.info_labels["Equipo de Fútbol:"].config(text=jugador.get("equipo", ""))
                    self.jugador_id = jugador.get("id")
                    print("Jugador encontrado con ID:", self.jugador_id)

                    evento = jugador.get("evento", {})
                    self.info_labels["ID Evento:"].config(text=evento.get("idEvento", ""))
                else:
                    messagebox.showinfo("Sin resultados", "No hay jugadores para ese evento.")
                    self.limpiar_info()
            elif resp.status_code == 404:
                messagebox.showinfo("Sin resultados", "Jugador no encontrado.")
                self.limpiar_info()
            else:
                messagebox.showerror("Error", f"Código: {resp.status_code}\n{resp.text}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")

    def limpiar_info(self):
        for lbl in self.info_labels.values():
            lbl.config(text="")

