import tkinter as tk
from tkinter import ttk, messagebox
import requests

API_SEDES = "http://localhost:8092/api/sedes/listar_sede"

class GUIListarSedes(tk.Toplevel):
    def __init__(self, master=None):
        super().__init__(master)
        self.title("Listar Sede")
        self.geometry("700x400")
        self.configure(bg="white")

        tk.Label(self, text="Listado de Sedes", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        # Tabla sin columna Id
        columns = ("nombre", "direccion", "telefono")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("direccion", text="Dirección")
        self.tree.heading("telefono", text="Teléfono")

        self.tree.column("nombre", width=200)
        self.tree.column("direccion", width=300)
        self.tree.column("telefono", width=150)

        self.tree.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        # Botones
        btn_frame = tk.Frame(self, bg="white")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Listar", command=self.listar_sedes, bg="#007acc", fg="white", width=12).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Cerrar", command=self.destroy, bg="#007acc", fg="white", width=12).pack(side=tk.LEFT, padx=10)

    def listar_sedes(self):
        try:
            response = requests.get(API_SEDES)
            print("Código:", response.status_code)
            print("Respuesta:", response.text)
            if response.status_code == 200:
                sedes = response.json()
                self.tree.delete(*self.tree.get_children())
                if sedes:
                    for sede in sedes:
                        self.tree.insert("", tk.END, values=(
                            sede.get("nombre", ""),
                            sede.get("direccion", ""),
                            sede.get("telefono", "")
                        ))
                else:
                    messagebox.showinfo("Sin datos", "No hay sedes registradas.")
            else:
                messagebox.showerror("Error", f"No se pudo obtener la lista (código {response.status_code})")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar al backend.\n\n{e}")
