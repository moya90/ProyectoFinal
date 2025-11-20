import tkinter as tk
from tkinter import messagebox
import requests

API_BASE = "http://localhost:8091/api/jugadores"

class GUIActualizarJugador(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Actualizar Jugador")
        self.geometry("580x600")
        self.configure(bg="white")
        self.resizable(False, False)

        try:
            self.img = tk.PhotoImage(file="images/player.png")
            self.label_img = tk.Label(self, image=self.img, bg="white")
            self.label_img.place(x=50, y=10, width=80, height=80)
        except Exception as e:
            print("Imagen no encontrada:", e)

        tk.Label(self, text="ACTUALIZAR JUGADOR ", font=("Verdana", 18, "bold"), bg="white").place(x=100, y=35)
        self.crear_formulario()

    def crear_formulario(self):
        # Campo para buscar por ID de evento
        tk.Label(self, text="ID Evento:", font=("Verdana", 11), bg="white").place(x=50, y=100)
        self.txtId = tk.Entry(self, font=("Verdana", 11))
        self.txtId.place(x=220, y=100, width=280)

        tk.Button(self, text="Buscar", font=("Verdana", 11, "bold"), command=self.buscar_jugador).place(x=150, y=150, width=100)
        tk.Button(self, text="Cerrar", font=("Verdana", 11, "bold"), command=self.destroy).place(x=330, y=150, width=100)

        # Campos para actualizar
        labels = ["Nombre:", "Edad:", "Altura (m):", "Peso (kg):", "Equipo de Fútbol:", "ID Evento:"]
        self.entries = {}

        for i, text in enumerate(labels):
            tk.Label(self, text=text, font=("Verdana", 11), bg="white").place(x=50, y=200 + i * 45)
            entry = tk.Entry(self, font=("Verdana", 11))
            entry.place(x=220, y=200 + i * 45, width=280)
            self.entries[text] = entry

        tk.Button(self, text="Actualizar", font=("Verdana", 11, "bold"), command=self.actualizar_jugador).place(x=220, y=490, width=140)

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
                    jugador = jugadores[0]  # Tomamos el primero
                    self.jugador_id = jugador.get("id", {})  # Guardamos el ID del evento

                    self.entries["Nombre:"].delete(0, tk.END)
                    self.entries["Nombre:"].insert(0, jugador.get("nombre", ""))

                    self.entries["Edad:"].delete(0, tk.END)
                    self.entries["Edad:"].insert(0, jugador.get("edad", ""))

                    self.entries["Altura (m):"].delete(0, tk.END)
                    self.entries["Altura (m):"].insert(0, jugador.get("altura", ""))

                    self.entries["Peso (kg):"].delete(0, tk.END)
                    self.entries["Peso (kg):"].insert(0, jugador.get("peso", ""))

                    self.entries["Equipo de Fútbol:"].delete(0, tk.END)
                    self.entries["Equipo de Fútbol:"].insert(0, jugador.get("equipo", ""))

                    evento = jugador.get("evento", {})
                    self.entries["ID Evento:"].delete(0, tk.END)
                    self.entries["ID Evento:"].insert(0, evento.get("idEvento", ""))


                    
                else:
                    messagebox.showinfo("Sin resultados", "No hay jugadores para ese evento.")
            elif resp.status_code == 404:
                messagebox.showinfo("Sin resultados", "Jugador no encontrado.")
            else:
                messagebox.showerror("Error", f"Código: {resp.status_code}\n{resp.text}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")

    def validar(self):
        try:
            for label in ["Nombre:", "Edad:", "Altura (m):", "Peso (kg):", "Equipo de Fútbol:", "ID Evento:"]:
                valor = self.entries[label].get().strip()
                if not self.entries["ID Evento:"].get().strip():
                    raise ValueError("El campo 'ID Evento:' es obligatorio.")


            int(self.entries["Edad:"].get())
            float(self.entries["Altura (m):"].get())
            float(self.entries["Peso (kg):"].get())
            int(self.entries["ID Evento:"].get())


            return True
        except Exception as e:
            messagebox.showwarning("Validación", str(e))
            return False

    def actualizar_jugador(self):
        if not self.validar():
            return

        jugador_id = getattr(self, "jugador_id", None)
        if not jugador_id:
            messagebox.showwarning("Validación", "Primero busca un jugador por evento.")
            return

        payload = {
            "nombre": self.entries["Nombre:"].get(),
            "edad": int(self.entries["Edad:"].get()),
            "altura": float(self.entries["Altura (m):"].get()),
            "peso": float(self.entries["Peso (kg):"].get()),
            "equipo": self.entries["Equipo de Fútbol:"].get(),
            "evento": {
            "idEvento": int(self.entries["ID Evento:"].get())
            }



        }

        try:
            auth = ("admin", "admin")
            headers = {"Content-Type": "application/json"}

            resp = requests.put(f"{API_BASE}/{jugador_id}", json=payload, auth=auth, headers=headers)

            if resp.status_code == 200:
                messagebox.showinfo("Éxito", "Jugador actualizado correctamente.")
            else:
                messagebox.showerror("Error", f"Código: {resp.status_code}\n{resp.text}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")


