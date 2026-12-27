import pandas as pd

def extract_data(ruta):
    datos = pd.read_csv(ruta, encoding="utf-8")
    return datos    