"""
interfaz.py

Módulo encargado de la interacción con el usuario.
Gestiona la entrada de datos y la visualización
de resultados en consola.

Autor: Santiago Olaya
"""

import pandas as pd


def solicitar_datos_usuario() -> tuple:
    """
    Solicita al usuario el departamento y el límite de registros.

    Retorna:
    -------
    tuple
        (departamento: str, limite: int)
    """

    departamento = input("Ingrese el nombre del departamento: ").strip()

    while True:
        try:
            limite = int(input("Ingrese el número de registros a consultar: "))
            if limite <= 0:
                print("El número debe ser mayor a cero.")
                continue
            break
        except ValueError:
            print("Debe ingresar un número válido.")

    return departamento, limite


def mostrar_resultados(df: pd.DataFrame) -> None:
    """
    Muestra los resultados formateados en consola.

    Parámetros:
    ----------
    df : pd.DataFrame
        DataFrame con los resultados filtrados.
    """

    print("\n===== RESULTADOS DE LA CONSULTA =====\n")

    # Usamos to_string para mejor formato en consola
    print(df.to_string(index=False))

    print("\n=====================================\n")