import argparse

from lector_archivos import LectorArchivos
from motor_inferencia import MotorInferencia


def convertir_evidencia(lista_evidencia):
    """
    Convierte:
    Rain=light Maintenance=no

    En:
    {
        "Rain": "light",
        "Maintenance": "no"
    }
    """

    evidencia = {}

    for item in lista_evidencia:
        if "=" not in item:
            raise ValueError(
                f"La evidencia '{item}' no tiene formato correcto. Usa Variable=valor."
            )

        variable, valor = item.split("=", 1)
        evidencia[variable.strip()] = valor.strip()

    return evidencia


def main():
    parser = argparse.ArgumentParser(
        description="Motor de Inferencia por Enumeración para Redes Bayesianas"
    )

    parser.add_argument(
        "--network",
        default="data/red_clase.txt",
        help="Ruta del archivo TXT con la estructura de la red."
    )

    parser.add_argument(
        "--cpt",
        default="data/probabilidades_clase.txt",
        help="Ruta del archivo TXT con las tablas de probabilidad."
    )

    parser.add_argument(
        "--query",
        default="Appointment",
        help="Variable que se quiere consultar."
    )

    parser.add_argument(
        "--evidence",
        nargs="*",
        default=["Rain=light", "Maintenance=no"],
        help="Evidencia en formato Variable=valor. Ejemplo: Rain=light Maintenance=no"
    )

    parser.add_argument(
        "--no-trace",
        action="store_true",
        help="Oculta la traza de inferencia."
    )

    args = parser.parse_args()

    red = LectorArchivos.cargar_red(args.network, args.cpt)

    red.mostrar_estructura()
    red.mostrar_tablas()

    evidencia = convertir_evidencia(args.evidence)

    motor = MotorInferencia(red)

    resultado = motor.consultar(
        variable_consulta=args.query,
        evidencia=evidencia,
        mostrar_traza=not args.no_trace
    )

    print("\n=== RESULTADO FINAL ===")
    print(f"P({args.query} | {evidencia})")

    for valor, probabilidad in resultado.items():
        print(f"{args.query} = {valor}: {probabilidad:.6f}")


if __name__ == "__main__":
    main()
