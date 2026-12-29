from pathlib import Path

def validar_archivo(ruta):
    archivo = Path(ruta)

    if not archivo.is_file():
        raise FileNotFoundError(
            f"No se encontró el archivo: {archivo}"
        )
    return archivo

import math

def validar_totales(df_original, df_integrado, columna):
    total_original = df_original[columna].sum()
    total_integrado = df_integrado[columna].sum()

    if not math.isclose(
        total_original,
        total_integrado,
        rel_tol=0,
        abs_tol=0.01
    ):
        raise ValueError(
            f"Los totales de {columna} no coinciden. "
            f"Original: {total_original}, "
            f"Integrado: {total_integrado}"
        )
    return True