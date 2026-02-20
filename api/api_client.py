"""
api_client.py

Módulo encargado de la conexión y consulta a la API pública
de datos abiertos de Colombia para obtener información
sobre casos positivos de COVID-19.

Autor: Santiago Olaya
"""

import pandas as pd
from sodapy import Socrata


class CovidAPIClient:
    """
    Clase encargada de realizar consultas a la API de datos.gov.co
    """

    def __init__(self):
        """
        Inicializa el cliente de conexión a la API pública.
        """
        self.client = Socrata("www.datos.gov.co", None)

    def consultar_casos(self, departamento: str, limite: int) -> pd.DataFrame:
        """
        Consulta los casos positivos de COVID-19 por departamento.
        """

        try:
            results = self.client.get(
                "gt2j-8ykr",
                limit=limite,
                where=f"departamento_nom='{departamento.upper()}'"
            )

            df = pd.DataFrame.from_records(results)

            if df.empty:
                raise ValueError("No se encontraron resultados para el departamento ingresado.")

            # Diccionario de columnas esperadas (original -> nombre requerido)
            columnas_mapeo = {
                "ciudad_municipio_nom": "Ciudad",
                "departamento_nom": "Departamento",
                "edad": "Edad",
                "fuente_tipo_contagio": "Tipo",
                "estado": "Estado",
                "pais_viajo_1_nom": "Pais_Procedencia"
            }

            # Asegurar que todas las columnas existan
            for col in columnas_mapeo.keys():
                if col not in df.columns:
                    df[col] = "No disponible"

            # Filtrar columnas necesarias
            df_filtrado = df[list(columnas_mapeo.keys())]

            # Renombrar columnas
            df_filtrado = df_filtrado.rename(columns=columnas_mapeo)

            return df_filtrado

        except Exception as e:
            raise Exception(f"Error al consultar la API: {e}")