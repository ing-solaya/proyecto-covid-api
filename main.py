"""
main.py

Punto de entrada del sistema.
Coordina la interacción entre el módulo UI y el módulo API.

Autor: Santiago Olaya
"""

from api.api_client import CovidAPIClient
from ui.interfaz import solicitar_datos_usuario, mostrar_resultados


def main():
    """
    Función principal del programa.
    """

    try:
        # Solicitar datos al usuario
        departamento, limite = solicitar_datos_usuario()

        # Crear cliente API
        api_client = CovidAPIClient()

        # Consultar datos
        resultados = api_client.consultar_casos(departamento, limite)

        # Mostrar resultados
        mostrar_resultados(resultados)

    except Exception as e:
        print(f"\nOcurrió un error: {e}\n")


if __name__ == "__main__":
    main()