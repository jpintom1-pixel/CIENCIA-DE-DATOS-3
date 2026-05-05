import pandas as pd

print("🚀 Inicio ETL")

# Leer usando la fila correcta como encabezado
df = pd.read_excel("Datos_Reto.xlsx", header=6)

print("Columnas detectadas:")
print(df.columns.tolist())

# Limpiar nombres de columnas
df.columns = df.columns.str.strip()

print("📊 Datos cargados correctamente")

# Eliminar columnas innecesarias
df = df.drop(columns=["Unnamed: 0"], errors='ignore')

# Eliminar registros sin ID
df = df.dropna(subset=["ID"])

# Eliminar registros sin Área
df = df.dropna(subset=["Área"])

# Manejo de nombres
df["Nombre"] = df["Nombre"].fillna("")
df[["Nombre", "Apellidos"]] = df["Nombre"].str.split(" ", n=1, expand=True)

# Formato texto
df["Nombre"] = df["Nombre"].str.title()
df["Apellidos"] = df["Apellidos"].str.title()

# Reemplazar null en bono
df["Bono (USD)"] = df["Bono (USD)"].fillna(0)

# Eliminar duplicados
df = df.drop_duplicates(subset=["ID"])

# Quitar espacios
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# Formato fecha
df["Fecha de contratación"] = pd.to_datetime(df["Fecha de contratación"], errors='coerce')

# Guardar archivo limpio
df.to_excel("Datos_Limpios.xlsx", index=False)

print("💾 Archivo creado correctamente")
print(df.info())
print(df.head())