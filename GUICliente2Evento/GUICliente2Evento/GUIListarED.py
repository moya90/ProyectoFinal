import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import requests

class GUIListarED(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Listar Evento Deportivo")
        self.geometry("800x500")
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
        tk.Label(self, text="Listar Evento Deportivo", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

        # Tabla
        columnas = ("IdEvento", "Nombre", "Ciudad", "Asistentes", "Fecha", "ValorEntrada", "TipoDeporte")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings")
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=100, anchor="center")
        self.tabla.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Botones
        tk.Button(self, text="Listar", command=self.listar_eventos, bg="#007acc", fg="white").pack(side=tk.LEFT, padx=100, pady=10)
        tk.Button(self, text="Cerrar", command=self.destroy, bg="#007acc", fg="white").pack(side=tk.RIGHT, padx=100, pady=10)

    def listar_eventos(self):
        self.tabla.delete(*self.tabla.get_children())
        response = requests.get("http://localhost:8091/api/eventos/listar")
        if response.status_code == 200:
            eventos = response.json()
            for evento in eventos:
                self.tabla.insert("", tk.END, values=(
                    evento["idEvento"],
                    evento["nombre"],
                    evento["ciudad"],
                    evento["asistentes"],
                    evento["fecha"],
                    evento["valorEntrada"],
                    evento["tipoDeporte"]
                ))
        else:
            self.tabla.insert("", tk.END, values=("Error", "al", "obtener", "eventos", "", "", ""))
