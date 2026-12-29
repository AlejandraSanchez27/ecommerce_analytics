from src.extract import extract_data
from src.transform import transformar_fechas, validar_ids, validar_correspondencias, integrar_datasets
from src.utils import validar_archivo, validar_totales

# Carga de los tres datasets
df_ventas = extract_data("data/raw/amazon_ecommerce_1M.csv")
df_costes = extract_data("data/raw/costos_transacciones.csv")
df_costos_fijos = extract_data("data/raw/costos_fijos_mensuales.csv")

# Validación de los datasets cargados
print("Ventas dataset:", df_ventas.shape)
print("Costes dataset:", df_costes.shape)
print("Costos fijos dataset:", df_costos_fijos.shape)

# Validacion de formato de fechas en los datasets
df_ventas = transformar_fechas(df_ventas, "purchase_date")
df_costes = transformar_fechas(df_costes, "purchase_date")
df_costos_fijos = transformar_fechas(df_costos_fijos, "mes")

# Validación de IDs duplicados en los datasets
columnas_id = ["user_id", "product_id", "purchase_date"]

duplicados_ventas = validar_ids(df_ventas, columnas_id)
duplicados_costes = validar_ids(df_costes, columnas_id)


print(f"Duplicados en ventas:", duplicados_ventas)
print(f"Duplicados en costes:", duplicados_costes)

# Validación de correspondencias entre los datasets de ventas y costes
correspondencias = validar_correspondencias(df_ventas, df_costes, columnas_id)
print("Correspondencias entre ventas y costes:", correspondencias)

# Integración de los datasets de ventas y costes
df_integrado = integrar_datasets(df_ventas, df_costes, columnas_id)
print("Dataset integrado:", df_integrado.shape)

# Validación de totales entre los datasets originales y el dataset integrado
validar_totales(df_ventas, df_integrado, "final_price")
validar_totales(df_costes, df_integrado, "costo_variable_total")