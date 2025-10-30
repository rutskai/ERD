import pandas as pd

df_grades = pd.read_csv("./Unidad 3/notas.csv") 

# estadísticas
mean_grade = df_grades["Nota"].mean()
max_grade = df_grades["Nota"].max()
min_grade = df_grades["Nota"].min()

print("\nEstadísticas de notas:")
print(f"Media: {mean_grade:.2f}, Maximo: {max_grade}, Minimo: {min_grade}")

def categorize(nota):
    if nota >= 9:
        return "Excelente"
    elif nota >= 7:
        return "Notable"
    elif nota >= 5:
        return "Aprovado"
    else:
        return "Suspendido"

df_grades["Categoria"] = df_grades["Nota"].apply(categorize)
print("\nDataFrame con categoria de notas:")
print(df_grades)


df_sales = pd.read_csv("./Unidad 3/ventas.csv")  


df_sales_clean = df_sales[(df_sales["Cantidad"] > 0) & (df_sales["Fecha"] != "")].copy()

df_sales_clean["Total"] = df_sales_clean["Cantidad"] * df_sales_clean["Precio"]
total_per_product = df_sales_clean.groupby("Producto")["Total"].sum().reset_index()

print("\nTotal de ventas por producto (datos limpios):")
print(total_per_product)