import pandas as pd


data_students = {
    "name": ["Carlos Perez", "Marta Sanchez", "Luis Gomez", "Ana Ruiz", "Luis Skr", None],
    "age": [20, 21, None, 22, None, None],
    "grade": [8.5, None, 7.0, 9.0, 7.0, None],
    "price": ["12.5", "8.0", "15.0", None, "15.0", "10.0"]
}

df_students = pd.DataFrame(data_students)


df_students = df_students.dropna(how="all")
df_students["age"] = df_students["age"].fillna(df_students["age"].mean())
df_students["grade"] = df_students["grade"].fillna(df_students["grade"].mean())
df_students = df_students.drop_duplicates()
df_students["price"] = pd.to_numeric(df_students["price"], errors="coerce")


df_students["Result"] = df_students["grade"].apply(lambda x: "Passed" if x >= 5 else "Failed")


data_sales = {
    "Producto": ["Naranja", "Manzana", "Platano", "Kiwi", "Fresa"],
    "Cantidad": [12, 8, 15, 5, 20],
    "Precio": [0.5, 0.8, 0.3, 1.0, 2.0]
}
df_sales = pd.DataFrame(data_sales)
df_sales_filtered = df_sales[df_sales["Cantidad"] > 10]


df_students_sorted = df_students.sort_values(by="grade", ascending=False)


print("\nDataFrame de alumnos con columna 'Result':")
print(df_students)

print("\nProductos con mas de 10 unidades vendidas:")
print(df_sales_filtered)

print("\nAlumnos ordenados por nota de mayor a menor:")
print(df_students_sorted)