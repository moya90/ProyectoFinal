import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from datetime import datetime

class GUIActualizarED(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Actualizar Evento Deportivo")
        self.geometry("500x550")
        self.configure(bg="white")

        # Ícono deportivo
        try:
            icono = Image.open("images/player.png")
            icono = icono.resize((60, 60))
            self.icono_img = ImageTk.PhotoImage(icono)
            tk.Label(self, image=self.icono_img, bg="white").place(x=10, y=10)
        except Exception as e:
            print("Error al cargar ícono:", e)

        # Campo de búsqueda
        tk.Label(self, text="ID Evento:", bg="white").pack()
        self.id_entry = tk.Entry(self)
        self.id_entry.pack()

        tk.Button(self, text="Buscar", command=self.buscar_evento, bg="#007acc", fg="white", font=("Arial", 10, "italic")).place(x=150, y=60, width=80)
        tk.Button(self, text="Cerrar", command=self.destroy, bg="#007acc", fg="white", font=("Arial", 10, "italic")).place(x=250, y=60, width=80)

        # Campos editables
        self.campos = {}
        for campo in ["Nombre", "Ciudad", "Asistentes", "Fecha", "Valor Entrada", "Tipo Deporte"]:
            label = tk.Label(self, text=f"{campo}:", bg="white")
            label.pack()
            entry = tk.Entry(self)
            entry.pack()
            entry.config(state="disabled")
            self.campos[campo] = entry

        # Botones de edición
        tk.Button(self, text="Editar", command=self.habilitar_edicion, bg="#007acc", fg="white").pack(pady=5)
        tk.Button(self, text="Guardar", command=self.guardar_cambios, bg="#007acc", fg="white").pack(pady=5)

    def buscar_evento(self):
        evento_id = self.id_entry.get()
        response = requests.get(f"http://localhost:8082/api/eventos/{evento_id}")
        if response.status_code == 200:
            self.evento = response.json()
            for campo in self.campos:
                self.campos[campo].config(state="normal")
                self.campos[campo].delete(0, tk.END)

            self.campos["Nombre"].insert(0, self.evento["nombre"])
            self.campos["Ciudad"].insert(0, self.evento["ciudad"])
            self.campos["Asistentes"].insert(0, self.evento["asistentes"])
            self.campos["Fecha"].insert(0, self.evento["fecha"])
            self.campos["Valor Entrada"].insert(0, self.evento["valorEntrada"])
            self.campos["Tipo Deporte"].insert(0, self.evento["tipoDeporte"])

            for campo in self.campos.values():
                campo.config(state="disabled")
        else:
            messagebox.showerror("Error", "Evento no encontrado")

    def habilitar_edicion(self):
        for campo in self.campos.values():
            campo.config(state="normal")

    def guardar_cambios(self):
        try:
            fecha = datetime.strptime(self.campos["Fecha"].get(), "%Y-%m-%d").isoformat()
            data = {
                "id": int(self.id_entry.get()),
                "nombre": self.campos["Nombre"].get(),
                "ciudad": self.campos["Ciudad"].get(),
                "asistentes": int(self.campos["Asistentes"].get()),
                "fecha": fecha,
                "valorEntrada": float(self.campos["Valor Entrada"].get()),
                "tipoDeporte": self.campos["Tipo Deporte"].get()
            }
            response = requests.put(f"http://localhost:8091/api/eventos/actualizarEvento{id}", json=data)
            if response.status_code == 200:
                messagebox.showinfo("Éxito", "Evento actualizado correctamente")
                self.destroy()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el evento")
        except Exception as e:
            messagebox.showerror("Error", f"Datos inválidos: {e}")
