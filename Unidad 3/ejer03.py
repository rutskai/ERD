import pandas as pd
import os
print("Directorio actual:", os.getcwd())


df_students = pd.read_csv("./Unidad 3/alumnos.csv") 
print("\nPrimeras 5 filas del CSV:")
print(df_students.head())


df_clean = df_students.dropna()
df_clean.to_csv("neteja.csv", index=False)
print("\nArchivo 'neteja.csv' guardado sin valores nulos.")

df_alumnes = pd.read_csv("./Unidad 3/alumnos.csv") 
df_notes = pd.read_csv("./Unidad 3/notas.csv")      


df_merged = pd.merge(df_alumnes, df_notes, on="Nombre", how="inner")

print("\nDataFrame fusionado:")
print(df_merged)