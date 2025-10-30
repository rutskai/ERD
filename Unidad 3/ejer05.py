import pandas as pd
import seaborn as sns


data = sns.load_dataset("iris")

print("Dataset original:")
print(data.head())


print("\nValores nulos antes de limpiar:")
print(data.isnull().sum())

data = data.fillna(data.mean(numeric_only=True))

data['species'] = data['species'].astype(str)


data['total_length'] = data['sepal_length'] + data['petal_length']
data['long_sepal'] = data['sepal_length'] > 5

print("\nDataset con nuevas columnas:")
print(data.head())


data.to_csv("iris.csv", index=False, encoding='utf-8-sig')

print("\nArchivo 'iris.csv' exportado correctamente :3")