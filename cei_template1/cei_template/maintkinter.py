import tkinter as tk
from tkinter import ttk
import os
import sys
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from cei_template.Fachadataller import Fachadataller

sys.path.append(os.path.abspath("cei_template"))

class AppTaller:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Vehículos - Taller")
        self.root.geometry("800x600")

        # 1. Instanciamos tu clase Fachada
        self.fachada = Fachadataller()

        # 2. Construimos la interfaz
        self.crear_interfaz()

    def crear_interfaz(self):
        # Frame principal para darle un poco de margen
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Menú superior de botones
        frame_botones = ttk.Frame(main_frame)
        frame_botones.pack(fill=tk.X, pady=(0, 10))

        btn_tabla = ttk.Button(frame_botones, text="Ver Datos (Tabla)", command=self.mostrar_tabla)
        btn_tabla.pack(side=tk.LEFT, padx=5)

        btn_grafico = ttk.Button(frame_botones, text="Ver Gráfico", command=self.mostrar_grafico)
        btn_grafico.pack(side=tk.LEFT, padx=5)

        # Contenedores dinámicos (alternaremos entre ellos)
        self.frame_contenido = ttk.Frame(main_frame)
        self.frame_contenido.pack(fill=tk.BOTH, expand=True)
        
        # Mostrar la tabla por defecto al iniciar
        self.mostrar_tabla()

    def limpiar_contenido(self):
        """Elimina los widgets actuales del frame de contenido para evitar superposiciones."""
        for widget in self.frame_contenido.winfo_children():
            widget.destroy()

    def mostrar_tabla(self):
        self.limpiar_contenido()

        # Obtenemos el DataFrame usando tu fachada
        df_vehiculos = self.fachada.get_vehiculos()

        if df_vehiculos.empty:
            ttk.Label(self.frame_contenido, text="No hay datos en la base de datos.").pack(pady=20)
            return

        # Creamos un Treeview para mostrar el DataFrame de Pandas
        columnas = list(df_vehiculos.columns)
        tree = ttk.Treeview(self.frame_contenido, columns=columnas, show="headings")

        # Configuramos los encabezados de las columnas
        for col in columnas:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor=tk.CENTER)

        # Insertamos las filas del DataFrame
        for _, fila in df_vehiculos.iterrows():
            tree.insert("", tk.END, values=list(fila))

        # Añadimos barras de desplazamiento (scrollbars)
        scrollbar_y = ttk.Scrollbar(self.frame_contenido, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar_y.set)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def mostrar_grafico(self):
        self.limpiar_contenido()

        # Obtenemos el gráfico usando tu fachada
        # NOTA: Asumimos que get_grafico() retorna un objeto Figure de Matplotlib
        figura = self.fachada.get_grafico().gcf()

        if figura:
            # Incrustamos la figura de Matplotlib en Tkinter
            canvas = FigureCanvasTkAgg(figura, master=self.frame_contenido)
            canvas.draw()
            
            # Colocamos el widget del canvas en la interfaz
            widget_grafico = canvas.get_tk_widget()
            widget_grafico.pack(fill=tk.BOTH, expand=True)
        else:
            ttk.Label(self.frame_contenido, text="No se pudo generar el gráfico.").pack(pady=20)

# Bloque de ejecución principal
if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = AppTaller(ventana_principal)
    ventana_principal.mainloop()