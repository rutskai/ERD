import pandas as pd

data = {
    "name": ["Carlos Perez", "Marta Sanchez", "Luis Gomez", "Ana Ruiz", "Luis Skr", None],
    "age": [20, 21, None, 22, None, None],
    "grade": [8.5, None, 7.0, 9.0, 7.0, None],
    "attendance": ["95", "80", "100", None, "100", "90"]
}

df = pd.DataFrame(data)

df = df.dropna(how="all")

df["age"] = df["age"].fillna(df["age"].mean())
df["grade"] = df["grade"].fillna(df["grade"].mean())


df = df.drop_duplicates()

df["attendance"] = pd.to_numeric(df["attendance"], errors="coerce")
mean_attendance = df["attendance"].mean()


df["attendance"] = df["attendance"].fillna(mean_attendance)


df = df[["name", "age", "grade", "attendance"]]


print("\nDataFrame final:")
print(df)
print(f"\nMedia de asistencia: {mean_attendance:.2f}%")