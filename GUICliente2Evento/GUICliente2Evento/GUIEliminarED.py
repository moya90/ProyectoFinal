import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests

class GUIEliminarED(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Eliminar Evento Deportivo")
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

        # Título
        tk.Label(self, text="Eliminar Evento Deportivo", font=("Arial", 14, "bold"), bg="white").place(x=120, y=20)

        # Campo de búsqueda por ID
        tk.Label(self, text="ID Evento:", bg="white").place(x=50, y=80)
        self.id_entry = tk.Entry(self)
        self.id_entry.place(x=150, y=80, width=200)

        tk.Button(self, text="Buscar", command=self.buscar_evento, bg="#007acc", fg="white", font=("Arial", 10, "italic")).place(x=370, y=78, width=80)

        # Campos informativos
        self.campos = {}
        etiquetas = ["Nombre", "Ciudad", "Asistentes", "Fecha", "Valor Entrada", "Tipo Deporte"]
        for i, campo in enumerate(etiquetas):
            y_pos = 130 + i * 50
            tk.Label(self, text=f"{campo}:", bg="white").place(x=50, y=y_pos)
            entry = tk.Entry(self)
            entry.place(x=200, y=y_pos, width=200)
            entry.config(state="disabled")
            self.campos[campo] = entry

        # Botones de acción
        tk.Button(self, text="Eliminar", command=self.eliminar_evento, bg="#007acc", fg="white").place(x=130, y=450, width=100)
        tk.Button(self, text="Cerrar", command=self.destroy, bg="#007acc", fg="white").place(x=270, y=450, width=100)

    def buscar_evento(self):
        evento_id = self.id_entry.get()
        response = requests.get(f"http://localhost:8091/api/eventos/{evento_id}")
        if response.status_code == 200:
            evento = response.json()
            for campo in self.campos:
                self.campos[campo].config(state="normal")
                self.campos[campo].delete(0, tk.END)

            self.campos["Nombre"].insert(0, evento["nombre"])
            self.campos["Ciudad"].insert(0, evento["ciudad"])
            self.campos["Asistentes"].insert(0, evento["asistentes"])
            self.campos["Fecha"].insert(0, evento["fecha"])
            self.campos["Valor Entrada"].insert(0, evento["valorEntrada"])
            self.campos["Tipo Deporte"].insert(0, evento["tipoDeporte"])

            for campo in self.campos.values():
                campo.config(state="disabled")
        else:
            messagebox.showerror("Error", "Evento no encontrado")

    def eliminar_evento(self):
        evento_id = self.id_entry.get()
        confirm = messagebox.askyesno("Confirmar", "¿Estás seguro de que deseas eliminar este evento?")
        if confirm:
            response = requests.delete(f"http://localhost:8091/api/eventos/{evento_id}")
            if response.status_code in [200, 204]:
                messagebox.showinfo("Éxito", "Evento eliminado correctamente")
                self.destroy()
            else:
                messagebox.showerror("Error", f"No se pudo eliminar el evento (código {response.status_code})")


