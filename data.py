from typing import Dict, List, Tuple

# ==========================================
# CONSTANTES DE NEGOCIO (Reglas de Costo)
# ==========================================
COST_TRAVEL = 1      # Costo por viajar entre estaciones adyacentes
COST_TRANSFER = 3    # Costo penalizado por cambiar de línea (transbordo)

# ==========================================
# DEFINICIÓN DE LA RED (Topología)
# ==========================================
# Basado en el mapa oficial operativo (excluyendo líneas en construcción/proyecto).
# Nota: Para manejar la bifurcación de la Línea 2, se definen las dos rutas
# completas desde "El Silencio". Esto permite que el algoritmo de grafos
# entienda las conexiones sin necesidad de lógica adicional.

METRO_LINES: Dict[str, List[str]] = {
    "Línea 1": [
        "Propatria", "Pérez Bonalde", "Plaza Sucre", "Gato Negro", "Agua Salud",
        "Caño Amarillo", "Capitolio", "La Hoyada", "Parque Carabobo", "Bellas Artes",
        "Colegio de Ingenieros", "Plaza Venezuela", "Sabana Grande", "Chacaíto",
        "Chacao", "Altamira", "Miranda", "Los Dos Caminos", "Los Cortijos",
        "La California", "Petare", "Palo Verde"
    ],
    # Ramal 1 de la Línea 2: Hacia Las Adjuntas
    "Línea 2 (Adjuntas)": [
        "El Silencio", "Capuchinos", "Maternidad", "Artigas", "La Paz",
        "La Yaguara", "Carapita", "Antímano", "Mamera", "Ruiz Pineda",
        "Las Adjuntas"
    ],
    # Ramal 2 de la Línea 2: Hacia Zoológico
    "Línea 2 (Zoológico)": [
        "El Silencio", "Capuchinos", "Maternidad", "Artigas", "La Paz",
        "La Yaguara", "Carapita", "Antímano", "Mamera", "Caricuao",
        "Zoológico"
    ],
    "Línea 3": [
        "Plaza Venezuela", "Ciudad Universitaria", "Los Símbolos", "La Bandera",
        "El Valle", "Los Jardines", "Coche", "Mercado", "La Rinconada"
    ],
    "Línea 4": [
        "Capuchinos", "Teatros", "Nuevo Circo", "Parque Central", "Zona Rental"
    ]
}

# ==========================================
# PUNTOS DE TRANSFERENCIA (Conexiones Inter-línea)
# ==========================================
# Formato: (Estación Origen, Línea Origen, Estación Destino, Línea Destino)
# Se definen las conexiones explícitas donde se aplica el costo de transferencia.

TRANSFERS: List[Tuple[str, str, str, str]] = [
    # Conexión peatonal entre L1 y el inicio de L2 (ambos ramales)
    ("Capitolio", "Línea 1", "El Silencio", "Línea 2 (Adjuntas)"),
    ("Capitolio", "Línea 1", "El Silencio", "Línea 2 (Zoológico)"),

    # Hub de Plaza Venezuela / Zona Rental
    ("Plaza Venezuela", "Línea 1", "Plaza Venezuela", "Línea 3"),
    ("Zona Rental", "Línea 4", "Plaza Venezuela", "Línea 1"),
    ("Zona Rental", "Línea 4", "Plaza Venezuela", "Línea 3"),

    # Conexión entre L2 (ambos ramales) y L4 en Capuchinos
    ("Capuchinos", "Línea 2 (Adjuntas)", "Capuchinos", "Línea 4"),
    ("Capuchinos", "Línea 2 (Zoológico)", "Capuchinos", "Línea 4")
]