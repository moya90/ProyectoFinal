import tkinter as tk
from tkinter import Menu, messagebox
from PIL import Image, ImageTk

from GUICrearJugador import GUICrearJugador
from GUIBuscarJugador import GUIBuscarJugador
from GUIActualizarJugador import GUIActualizarJugador
from GUIEliminarJugador import GUIEliminarJugador
from GUIListarJugadoresPorEvento import GUIListarJugadoresPorEvento
from GUIListarJugadoresPorFiltro import GUIListarJugadoresPorFiltro
from GUIAcercaDe import GUIAcercaDe
from GUICrearSede import GUICrearSede
from GUIListarSedes import GUIListarSedes
from GUIBuscarSede import GUIBuscarSede
from GUIEliminarSede import GUIEliminarSede
from GUICrearED import GUICrearED
from GUIBuscarED import GUIBuscarED
from GUIEliminarED import GUIEliminarED
from GUIListarED import GUIListarED
from GUIListarParametroED import GUIListarParametroED
from GUIActualizarED import GUIActualizarED
from GUIActualizarSede import GUIActualizarSede



   
class GUIPrincipalJugadores:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Gestión de eventos, jugadores y sedes")
        self.root.geometry("588x400")
        self.root.config(bg="white")
        self.root.resizable(False, False)

        # Barra del menú
        menubar = Menu(self.root)

        # Menú Archivo
        archivo_menu = Menu(menubar, tearoff=0)
        archivo_menu.add_command(label="Salir", command=self.salir)
        menubar.add_cascade(label="Archivo", menu=archivo_menu)

        # Menú Jugadores
        jugador_menu = Menu(menubar, tearoff=0)
        jugador_menu.add_command(label="Crear", command=self.crear)
        jugador_menu.add_command(label="Buscar", command=self.buscar)
        jugador_menu.add_command(label="Actualizar", command=self.actualizar)
        jugador_menu.add_command(label="Eliminar", command=self.eliminar)
        jugador_menu.add_command(label="Listar por evento", command=self.listar_por_evento)
        jugador_menu.add_command(label="Listar por filtro", command=self.listar_por_filtro)
        menubar.add_cascade(label="Jugadores", menu=jugador_menu)
        sede_menu = Menu(menubar, tearoff=0)
        sede_menu.add_command(label="Crear", command=self.crear_sede)
        sede_menu.add_command(label="Listar", command=self.listar_sedes)
        sede_menu.add_command(label="Buscar", command=self.buscar_sede)
        sede_menu.add_command(label="Eliminar", command=self.eliminar_sede)
        sede_menu.add_command(label="Actualizar", command=self.actualizar_sede)
        menubar.add_cascade(label="Sedes", menu=sede_menu)
        ed_menu = Menu(menubar, tearoff=0)
        ed_menu.add_command(label="Crear", command=self.crear_ed)
        ed_menu.add_command(label="Buscar", command=self.buscar_ed)
        ed_menu.add_command(label="Eliminar", command=self.eliminar_ed)
        ed_menu.add_command(label="Listar", command=self.listar_ed)
        ed_menu.add_command(label="Listar por parámetro", command=self.listar_parametro_ed)
        menubar.add_cascade(label="Eventos Deportivos", menu=ed_menu)



        # Menú Ayuda
        ayuda_menu = Menu(menubar, tearoff=0)
        ayuda_menu.add_command(label="Acerca de", command=self.acerca_de)
        menubar.add_cascade(label="Ayuda", menu=ayuda_menu)

        self.root.config(menu=menubar)

        # Imagen principal
        try:
            imagen = Image.open("images/sede_deportiva.png")
            imagen = imagen.resize((350, 200))
            self.photo = ImageTk.PhotoImage(imagen)
            label_imagen = tk.Label(self.root, image=self.photo, bg="white")
            label_imagen.place(x=110, y=80)
        except Exception as e:
            print("Error al cargar la imagen:", e)

    # ====== FUNCIONES DEL MENÚ ======
    def salir(self):
        self.root.quit()

    def crear(self):
        GUICrearJugador(self.root)

    def buscar(self):
        GUIBuscarJugador(self.root)

    def actualizar(self):
        GUIActualizarJugador(self.root)

    def eliminar(self):
        GUIEliminarJugador(self.root)

    def listar_por_evento(self):
        GUIListarJugadoresPorEvento(self.root)

    def listar_por_filtro(self):
        GUIListarJugadoresPorFiltro(self.root)

    def acerca_de(self):
        GUIAcercaDe(self.root)
    
    def crear_sede(self):
        GUICrearSede(self.root)

    def actualizar_sede(self):
        GUIActualizarSede(self.root)

    def listar_sedes(self):
        GUIListarSedes(self.root)

    def buscar_sede(self):
        GUIBuscarSede(self.root)

    def eliminar_sede(self):
        GUIEliminarSede(self.root)
    def crear_ed(self):
        GUICrearED(self.root)

    def buscar_ed(self):
        GUIBuscarED(self.root)

    def eliminar_ed(self):
        GUIEliminarED(self.root)

    def listar_ed(self):
        GUIListarED(self.root)

    def listar_parametro_ed(self):
        GUIListarParametroED(self.root)


# ====== EJECUCIÓN ======
if __name__ == "__main__":
    root = tk.Tk()
    app = GUIPrincipalJugadores(root)
    root.mainloop()

