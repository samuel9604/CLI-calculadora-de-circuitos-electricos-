# utils.py — funciones compartidas para toda la calculadora

def pedir_float(mensaje):
    """Pide un número al usuario hasta que ingrese uno válido."""
    while True:
        try:
            valor = float(input(mensaje))
            return valor
        except ValueError:
            print("  ✗ Ingresa un número válido (ejemplo: 10, 4.7, 0.001)\n")


def separador():
    print("\n" + "─" * 48 + "\n")


def encabezado(titulo):
    separador()
    print(f"  {titulo}")
    separador()


def resultado(etiqueta, valor, unidad):
    """Imprime un resultado formateado."""
    # Elige notación automáticamente: científica si es muy pequeño/grande
    if abs(valor) < 0.001 or abs(valor) >= 1_000_000:
        print(f"  {etiqueta:<28} {valor:.4e} {unidad}")
    else:
        print(f"  {etiqueta:<28} {valor:.4f} {unidad}")


def mostrar_menu(opciones):
    """
    Muestra un menú numerado y devuelve la opción elegida (int).
    opciones: lista de strings
    """
    for i, opcion in enumerate(opciones, start=1):
        print(f"  [{i}] {opcion}")
    print("  [0] Volver")
    print()

    while True:
        try:
            eleccion = int(input("  Elige una opción: "))
            if 0 <= eleccion <= len(opciones):
                return eleccion
            print(f"  ✗ Ingresa un número entre 0 y {len(opciones)}\n")
        except ValueError:
            print("  ✗ Ingresa un número\n")
