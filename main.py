# main.py — punto de entrada de la calculadora de circuitos eléctricos

from utils import encabezado, mostrar_menu, separador
from divisores import menu_divisores
from filtros import menu_filtros


BANNER = """
╔══════════════════════════════════════════════════╗
║       Calculadora de Circuitos Eléctricos        ║
║               Ingeniería Electrónica             ║
╚══════════════════════════════════════════════════╝
"""


def main():
    print(BANNER)

    while True:
        print("  ¿Qué quieres calcular?\n")
        opcion = mostrar_menu([
            "Divisores  (tensión / corriente)",
            "Filtros    (RC, RL, RLC)",
        ])

        if opcion == 0:
            separador()
            print("  ¡Hasta luego!\n")
            break
        elif opcion == 1:
            menu_divisores()
        elif opcion == 2:
            menu_filtros()


if __name__ == "__main__":
    main()
