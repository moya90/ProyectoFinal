import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from tkcalendar import DateEntry 

class GUICrearED(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Crear Evento Deportivo")
        self.geometry("500x500")
        self.configure(bg="white")

        # Ícono deportivo
        try:
            icono = Image.open("images/player.png")
            icono = icono.resize((60, 60))
            self.icono_img = ImageTk.PhotoImage(icono)
            tk.Label(self, image=self.icono_img, bg="white").place(x=10, y=10)
        except Exception as e:
            print("Error al cargar ícono:", e)

        # Campos del formulario
        self.crear_campo("ID Evento:", "id")
        self.crear_campo("Nombre:", "nombre")
        self.crear_campo("Ciudad:", "ciudad")
        self.crear_campo("Asistentes:", "asistentes")
        self.crear_fecha()  # ✅ Campo especial para fecha con calendario
        self.crear_campo("Valor Entrada:", "valor_entrada")
        self.crear_campo("Tipo Deporte:", "tipo_deporte")

        # Botones
        tk.Button(self, text="Crear", command=self.crear_evento, bg="#007acc", fg="white").place(x=150, y=420, width=80)
        tk.Button(self, text="Cerrar", command=self.destroy, bg="#007acc", fg="white").place(x=250, y=420, width=80)

    def crear_campo(self, texto, atributo):
        label = tk.Label(self, text=texto, bg="white")
        label.pack()
        entry = tk.Entry(self)
        entry.pack()
        setattr(self, f"{atributo}_entry", entry)

    def crear_fecha(self):
        label = tk.Label(self, text="Fecha:", bg="white")
        label.pack()
        self.fecha_entry = DateEntry(self, date_pattern="yyyy-MM-dd", background="white", foreground="black")
        self.fecha_entry.pack()

    def crear_evento(self):
        try:
            fecha = self.fecha_entry.get_date().isoformat()  # ✅ Obtiene fecha del calendario
            data = {
                "idEvento": int(self.id_entry.get()),
                "nombre": self.nombre_entry.get(),
                "ciudad": self.ciudad_entry.get(),
                "asistentes": int(self.asistentes_entry.get()),
                "fecha": fecha,
                "valorEntrada": float(self.valor_entrada_entry.get()),
                "tipoDeporte": self.tipo_deporte_entry.get()
            }
            response = requests.post("http://localhost:8091/api/eventos/crear", json=data)
            if response.status_code in [200, 201]:
                messagebox.showinfo("Éxito", "Evento creado correctamente")
                self.destroy()
            else:
                messagebox.showerror("Error", "No se pudo crear el evento")
        except Exception as e:
            messagebox.showerror("Error", f"Datos inválidos: {e}")

