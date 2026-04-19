import pandas as pd
import os

ruta_directa = os.path.join(os.path.dirname(__file__), "vehiculos.csv")

class BaseDeDatos:
    def __init__(self):
        self.vehiculos = pd.DataFrame()
    
    def read_csv(self, file_path):
        try:
            self.vehiculos = pd.read_csv(file_path)
        except Exception as e:
            print(f"Error al leer el archivo CSV: {e}")

    def read_database(self):
        self.read_csv(ruta_directa)
        return self.vehiculos