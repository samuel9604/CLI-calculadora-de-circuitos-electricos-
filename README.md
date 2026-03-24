# Calculadora de Circuitos Eléctricos (CLI)

Herramienta de línea de comandos para calcular parámetros de circuitos eléctricos comunes. Desarrollada en Python puro, sin dependencias externas.

## Características

- **Divisor de tensión** — Vout, corriente total, potencia disipada por etapa
- **Divisor de corriente** — distribución de corriente entre ramas paralelas
- **Filtro RC** — frecuencia de corte, constante de tiempo, impedancia y fase a cualquier frecuencia
- **Filtro RL** — frecuencia de corte, constante de tiempo, impedancia y fase
- **Filtro RLC serie** — frecuencia de resonancia, factor de calidad Q, ancho de banda y tipo de amortiguamiento

## Uso

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/circuit-calculator.git
cd circuit-calculator

# Ejecutar (no requiere instalar nada, solo Python 3.x)
python main.py
```

Navega con los números del menú y sigue las instrucciones en pantalla.

## Ejemplo de sesión

```
╔══════════════════════════════════════════════════╗
║       Calculadora de Circuitos Eléctricos        ║
╚══════════════════════════════════════════════════╝

  ¿Qué quieres calcular?

  [1] Divisores  (tensión / corriente)
  [2] Filtros    (RC, RL, RLC)
  [0] Volver

  Elige una opción: 2

  ────────────────────────────────────────────────

  Filtros

  [1] Filtro RC  (1er orden)
  ...

  Frecuencia de corte  fc          1591.5494 Hz
  Constante de tiempo  τ           0.0001000 s
```

## Estructura del proyecto

```
circuit-calculator/
├── main.py        # Punto de entrada y menú principal
├── divisores.py   # Divisor de tensión y corriente
├── filtros.py     # Filtros RC, RL y RLC
├── utils.py       # Funciones compartidas (menús, formato)
└── README.md
```

## Tecnologías

- Python 3.x
- Módulo `math` (estándar, no requiere instalación)

## Próximas mejoras

- [ ] Cálculo de redes en escalera
- [ ] Exportar resultados a CSV
- [ ] Gráfica de respuesta en frecuencia (Bode) con matplotlib
- [ ] Conversión de unidades (µF → F, mH → H, kΩ → Ω)
