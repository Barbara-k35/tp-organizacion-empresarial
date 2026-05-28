import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("--- Iniciando Análisis Estadístico Algorítmico (Rol: Paco) ---")

# Simulamos datos de rendimiento/ventas de la empresa para el análisis
np.random.seed(42)
datos_simulados = {
    'Mes': ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio'],
    'Rendimiento_Productivo': np.random.randint(70, 100, 6),
    'Costos_Operativos': np.random.randint(40, 60, 6)
}
df = pd.DataFrame(datos_simulados)

# Guardamos los datos limpios en la carpeta 'datos'
df.to_csv('datos/datos_limpios.csv', index=False)
print("[OK] Datos guardados en 'datos/datos_limpios.csv'")

# Realizamos el análisis estadístico obligatorio
print("\n=== Reporte Estadístico ===")
print(df.describe())

# Generamos un producto/gráfico de resultados
plt.figure(figsize=(8, 5))
plt.plot(df['Mes'], df['Rendimiento_Productivo'], marker='o', color='teal', label='Rendimiento (%)')
plt.bar(df['Mes'], df['Costos_Operativos'], color='lightgray', label='Costos')
plt.title('Análisis de Rendimiento y Costos Empresariales')
plt.xlabel('Meses')
plt.ylabel('Escala de Valores')
plt.legend()
plt.grid(True, linestyle='--')

# Aseguramos que el gráfico se guarde en la carpeta 'resultados'
plt.savefig('resultados/grafico_rendimiento.png')
plt.close()
print("[OK] Gráfico estadístico guardado en 'resultados/grafico_rendimiento.png'")
print("--- Análisis finalizado con éxito ---")