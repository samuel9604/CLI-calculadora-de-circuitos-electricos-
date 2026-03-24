# divisores.py — divisor de tensión y divisor de corriente

import math
from utils import pedir_float, encabezado, resultado, mostrar_menu, separador


# ─── Divisor de tensión ────────────────────────────────────────────────────────

def divisor_tension():
    """
    Calcula la tensión de salida de un divisor resistivo.

        Vout = Vin * R2 / (R1 + R2)

    También calcula la corriente total y la potencia disipada.
    """
    encabezado("Divisor de tensión")
    print("  Esquema:  Vin ──R1──┬──R2── GND")
    print("                      └── Vout\n")

    vin = pedir_float("  Tensión de entrada  Vin  (V)  : ")
    r1  = pedir_float("  Resistencia R1      (Ω)  : ")
    r2  = pedir_float("  Resistencia R2      (Ω)  : ")

    if r1 + r2 == 0:
        print("\n  ✗ R1 + R2 no puede ser cero.")
        return

    vout      = vin * r2 / (r1 + r2)
    i_total   = vin / (r1 + r2)
    p_total   = vin * i_total
    p_r1      = i_total ** 2 * r1
    p_r2      = i_total ** 2 * r2

    separador()
    resultado("Tensión de salida  Vout", vout,    "V")
    resultado("Corriente total    I",   i_total, "A")
    resultado("Potencia total     P",   p_total, "W")
    resultado("Potencia en R1     P_R1", p_r1,   "W")
    resultado("Potencia en R2     P_R2", p_r2,   "W")
    separador()


# ─── Divisor de corriente ─────────────────────────────────────────────────────

def divisor_corriente():
    """
    Calcula las corrientes en dos ramas paralelas.

        I1 = Itotal * R2 / (R1 + R2)
        I2 = Itotal * R1 / (R1 + R2)
    """
    encabezado("Divisor de corriente")
    print("  Esquema:  Itotal ──┬── R1 ──┐")
    print("                     └── R2 ──┘── GND\n")

    i_total = pedir_float("  Corriente total   Itotal (A)  : ")
    r1      = pedir_float("  Resistencia R1              (Ω)  : ")
    r2      = pedir_float("  Resistencia R2              (Ω)  : ")

    if r1 + r2 == 0:
        print("\n  ✗ R1 + R2 no puede ser cero.")
        return

    i1    = i_total * r2 / (r1 + r2)
    i2    = i_total * r1 / (r1 + r2)
    v_nodo = i1 * r1   # tensión en el nodo común

    separador()
    resultado("Corriente por R1   I1", i1,     "A")
    resultado("Corriente por R2   I2", i2,     "A")
    resultado("Tensión en el nodo  V", v_nodo, "V")
    separador()


# ─── Menú del módulo ──────────────────────────────────────────────────────────

def menu_divisores():
    while True:
        encabezado("Divisores")
        opcion = mostrar_menu([
            "Divisor de tensión",
            "Divisor de corriente",
        ])
        if opcion == 0:
            break
        elif opcion == 1:
            divisor_tension()
        elif opcion == 2:
            divisor_corriente()

        input("\n  Presiona Enter para continuar...")
