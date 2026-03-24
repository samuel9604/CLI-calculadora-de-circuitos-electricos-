# filtros.py — filtros RC, RL y RLC

import math
from utils import pedir_float, encabezado, resultado, mostrar_menu, separador


# ─── Filtro RC ────────────────────────────────────────────────────────────────

def filtro_rc():
    """
    Filtro RC de primer orden (pasa-bajos o pasa-altos).

    Frecuencia de corte:  fc = 1 / (2π · R · C)
    Impedancia a f dada:  Z  = sqrt(R² + Xc²)   donde Xc = 1/(2π·f·C)
    """
    encabezado("Filtro RC")
    print("  Pasa-bajos:  Vin ──R──┬── Vout      Pasa-altos: Vin ──C──┬── Vout")
    print("                        └──C── GND                          └──R── GND\n")

    r = pedir_float("  Resistencia R  (Ω)  : ")
    c = pedir_float("  Capacitancia C  (F)  : ")

    if r <= 0 or c <= 0:
        print("\n  ✗ R y C deben ser mayores que cero.")
        return

    fc  = 1 / (2 * math.pi * r * c)
    tau = r * c   # constante de tiempo

    separador()
    resultado("Frecuencia de corte  fc", fc,  "Hz")
    resultado("Frecuencia de corte  ωc", 2 * math.pi * fc, "rad/s")
    resultado("Constante de tiempo  τ",  tau, "s")

    # Impedancia a una frecuencia de interés
    print()
    calcular = input("  ¿Calcular impedancia a una frecuencia? (s/n): ").strip().lower()
    if calcular == "s":
        f = pedir_float("  Frecuencia  f  (Hz)  : ")
        xc  = 1 / (2 * math.pi * f * c)
        z   = math.sqrt(r**2 + xc**2)
        fase = math.degrees(math.atan(-xc / r))   # ángulo de fase en grados
        resultado("Reactancia capacitiva Xc", xc,   "Ω")
        resultado("Impedancia total       |Z|", z,  "Ω")
        resultado("Ángulo de fase         φ",  fase, "°")

    separador()


# ─── Filtro RL ────────────────────────────────────────────────────────────────

def filtro_rl():
    """
    Filtro RL de primer orden.

    Frecuencia de corte:  fc = R / (2π · L)
    Impedancia a f dada:  Z  = sqrt(R² + XL²)   donde XL = 2π·f·L
    """
    encabezado("Filtro RL")
    print("  Pasa-bajos:  Vin ──L──┬── Vout")
    print("                        └──R── GND\n")

    r = pedir_float("  Resistencia R  (Ω)  : ")
    l = pedir_float("  Inductancia L   (H)  : ")

    if r <= 0 or l <= 0:
        print("\n  ✗ R y L deben ser mayores que cero.")
        return

    fc  = r / (2 * math.pi * l)
    tau = l / r

    separador()
    resultado("Frecuencia de corte  fc", fc,  "Hz")
    resultado("Frecuencia de corte  ωc", 2 * math.pi * fc, "rad/s")
    resultado("Constante de tiempo  τ",  tau, "s")

    print()
    calcular = input("  ¿Calcular impedancia a una frecuencia? (s/n): ").strip().lower()
    if calcular == "s":
        f  = pedir_float("  Frecuencia  f  (Hz)  : ")
        xl = 2 * math.pi * f * l
        z  = math.sqrt(r**2 + xl**2)
        fase = math.degrees(math.atan(xl / r))
        resultado("Reactancia inductiva  XL", xl,   "Ω")
        resultado("Impedancia total      |Z|", z,   "Ω")
        resultado("Ángulo de fase        φ",  fase, "°")

    separador()


# ─── Filtro RLC ───────────────────────────────────────────────────────────────

def filtro_rlc():
    """
    Filtro RLC serie de segundo orden.

    Frecuencia de resonancia:  f0 = 1 / (2π · sqrt(L·C))
    Factor de calidad:         Q  = (1/R) · sqrt(L/C)
    Ancho de banda:            BW = f0 / Q  = R / (2π·L)
    Amortiguamiento:           ζ  = 1 / (2Q)
    """
    encabezado("Filtro RLC serie")
    print("  Vin ──R──L──C──┬── Vout (pasa-banda sobre C)\n")

    r = pedir_float("  Resistencia R  (Ω)  : ")
    l = pedir_float("  Inductancia L   (H)  : ")
    c = pedir_float("  Capacitancia C  (F)  : ")

    if r <= 0 or l <= 0 or c <= 0:
        print("\n  ✗ R, L y C deben ser mayores que cero.")
        return

    f0   = 1 / (2 * math.pi * math.sqrt(l * c))
    w0   = 2 * math.pi * f0
    q    = (1 / r) * math.sqrt(l / c)
    bw   = f0 / q
    zeta = 1 / (2 * q)

    # Tipo de respuesta según amortiguamiento
    if zeta < 1:
        tipo = "Subamortiguado  (oscilatorio)"
    elif zeta == 1:
        tipo = "Críticamente amortiguado"
    else:
        tipo = "Sobreamortiguado (sin oscilación)"

    separador()
    resultado("Frecuencia de resonancia f0", f0,   "Hz")
    resultado("Frecuencia angular       ω0", w0,   "rad/s")
    resultado("Factor de calidad        Q",  q,    "")
    resultado("Ancho de banda           BW", bw,   "Hz")
    resultado("Amortiguamiento          ζ",  zeta, "")
    print(f"  {'Tipo de respuesta':<28} {tipo}")
    separador()


# ─── Menú del módulo ──────────────────────────────────────────────────────────

def menu_filtros():
    while True:
        encabezado("Filtros")
        opcion = mostrar_menu([
            "Filtro RC  (1er orden)",
            "Filtro RL  (1er orden)",
            "Filtro RLC serie (2do orden)",
        ])
        if opcion == 0:
            break
        elif opcion == 1:
            filtro_rc()
        elif opcion == 2:
            filtro_rl()
        elif opcion == 3:
            filtro_rlc()

        input("\n  Presiona Enter para continuar...")
