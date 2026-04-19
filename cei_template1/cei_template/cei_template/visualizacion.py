import pandas as pd
import matplotlib.pyplot as plt

class visualizacion:
    def __init__(self):
        pass


    
    def mostrar_vehiculos(self, vehiculos):
        tipos = vehiculos['tipo_vehiculo'].value_counts()
        plt.figure(figsize=(8, 5))
        plt.bar(tipos.index, tipos.values, color=['blue', 'orange', 'green'])
        plt.title('Cantidad de Vehículos por Tipo')
        plt.xlabel('Tipo de Vehículo')
        plt.ylabel('Cantidad')
        plt.xticks(rotation=45)
        plt.tight_layout()
        return plt