from cei_template.basedeDatos import BaseDeDatos
from cei_template.visualizacion import visualizacion
import pandas as pd


class Fachadataller:
    def __init__(self):
        self.lista_vehiculos = pd.DataFrame()
        bd = BaseDeDatos()
        self.lista_vehiculos = bd.read_database()


    def get_vehiculos(self):
        return self.lista_vehiculos
    
    def get_grafico(self):
        vis = visualizacion()
        return vis.mostrar_vehiculos(self.lista_vehiculos)