import pandas as pd

def crear_datos():
    data = {
        'nombre': ['Ana', 'Luis', 'Marta', 'Juan', 'Elena'],
        'edad': [23, 45, 12, 34, 45],
        'ciudad': ['Santiago', 'Valparaíso', 'Concepción','Valparaíso', 'Santiago'],
        'puntos': [100, 200, 50, 120, 300]
    }
    # Convierte el diccionario a un DataFrame de pandas
    return pd.DataFrame(data)

def super_limpieza(df, *columnas_a_borrar, **filtros):
    # *args (columnas a borrar) : nombres de columnas que queremos quitar.
    # **kwargs (filtros) : pares clave-valor para filtrar el DataFrame.

    df_limpio = df.drop(columns=list(columnas_a_borrar))  # Elimina las columnas especificadas, ignora si no existen
    # {ciudad: 'Valparaíso'} -> columna = 'ciudad', valor = 'Valparaíso'    
    print(f"\n {df_limpio}")
    for columna, valor in filtros.items():
        if columna in df_limpio.columns:
            # Ejemplo : df_limpio = df_limpio[df_limpio['ciudad'] == 'Valparaíso']
            df_limpio = df_limpio[df_limpio[columna] == valor]  # Filtra el DataFrame según los filtros proporcionados
    return df_limpio
            


# Ejecución
if __name__ == "__main__":
    df_original = crear_datos()
    print("--Datos Originales--")
    print(df_original)

    # 'puntos' entra *args
    # ciudad = 'Valparaíso' entra **kwargs
    df_resultado = super_limpieza(df_original, 'puntos', ciudad='Valparaíso')
    print("\n--Datos Limpios--")
    print(df_resultado)