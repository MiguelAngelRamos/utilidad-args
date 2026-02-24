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
    # {ciudad: ['Valparaíso', 'Santiago']} -> columna = 'ciudad', valor = ['Valparaíso', 'Santiago']
    print(f"\n {df_limpio}")
    for columna, valor in filtros.items():
        if columna in df_limpio.columns:
            if isinstance(valor, list):
                # df_limpio[columna].isin(valor) devuelve una serie booleana que es True para las filas donde el valor de la columna coincide con alguno de los valores en la lista.
                df_limpio = df_limpio[df_limpio[columna].isin(valor)]  # Filtra el DataFrame según los filtros proporcionados
            else:
                df_limpio = df_limpio[df_limpio[columna] == valor]  # Filtra el DataFrame según los filtros proporcionados
    return df_limpio
            


# Ejecución
if __name__ == "__main__":
    df_original = crear_datos()
    print("--Datos Originales--")
    print(df_original)

    # 'puntos' entra *args
    # ciudad = 'Valparaíso' entra **kwargs
    df_resultado = super_limpieza(df_original, 'puntos', ciudad=['Valparaíso', 'Santiago'])
    print("\n--Datos Limpios--")
    print(df_resultado)