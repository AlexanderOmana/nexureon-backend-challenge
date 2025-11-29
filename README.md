# 🚇 Metro de Caracas - Pathfinder CLI

> **Solución al Desafío Técnico de Backend - Nexureon**
> * **Autor:** Alexander omaña
> * **Lenguaje:** Python 3.10+
> * **Algoritmo:** Dijkstra (Grafo Ponderado)

## 📖 Descripción del Proyecto

Esta aplicación de línea de comandos (CLI) modela la red del Metro de Caracas como un sistema de grafos para calcular la **ruta óptima** entre dos estaciones.

A diferencia de un buscador estándar que solo cuenta el número de paradas, este sistema implementa un **algoritmo de costo ponderado**. Esto permite tomar decisiones inteligentes: el sistema prefiere recorrer más estaciones en una misma línea si eso evita pagar la alta penalización de costo (tiempo/dinero) que implica hacer un transbordo.

---

## 🏗️ Arquitectura del Software

Para cumplir con el requerimiento de demostrar **mentalidad de arquitecto**, el sistema no es un script monolítico. Se ha implementado una arquitectura modular basada en **Separación de Responsabilidades (SoC)**:

### 📂 Estructura de Archivos

| Archivo | Capa (Rol) | Descripción Técnica |
| :--- | :--- | :--- |
| **`data.py`** | **Persistencia / Configuración** | Actúa como la base de datos del sistema. Contiene diccionarios puros (`METRO_LINES`, `TRANSFERS`) y reglas de costo. **No contiene lógica**, lo que permite que sea modificado fácilmente sin romper el código. |
| **`graph.py`** | **Lógica de Negocio** | El "motor" del sistema. Transforma los datos crudos en un **Grafo Dirigido**. Implementa el algoritmo de **Dijkstra** usando colas de prioridad (`heapq`) para garantizar una eficiencia de `O(E + V log V)`. |
| **`main.py`** | **Presentación / Interfaz** | El punto de entrada (Entry Point). Maneja la lectura de argumentos de la terminal, captura errores de usuario y formatea la salida visual requerida por Nexureon. |

---

## ⚙️ Lógica del Algoritmo (Cómo funciona)

El sistema utiliza un modelo de **Expansión de Estados**.
Para el algoritmo, "Plaza Venezuela" no es un solo punto, sino dos estados distintos conectados:

1.  **Estado A:** Estar en Plaza Venezuela (Línea 1).
2.  **Estado B:** Estar en Plaza Venezuela (Línea 3).
3.  **Arista de Transferencia:** Conecta A y B con un peso de **3 unidades**.

**Reglas de Costo:**
* Moverse a estación adyacente: **+1 unidad**.
* Cambiar de línea (Transbordo): **+3 unidades**.

---

## 🚀 Guía de Instalación y Ejecución

Sigue estos pasos para ejecutar el programa.

### 1. Requisitos Previos
* Tener instalado **Python 3**.
* No se requieren librerías externas (solo librería estándar).

### 2. Preparación
Asegúrate de que los tres archivos (`main.py`, `graph.py`, `data.py`) estén ubicados en la misma carpeta.

### 3. Ejecución
Toda la interacción se realiza a través del archivo `main.py`. Abre tu terminal en la carpeta del proyecto y utiliza la siguiente sintaxis:

```bash
python main.py "NOMBRE_ORIGEN" "NOMBRE_DESTINO"

⚠️ Importante: Usa siempre comillas dobles "" alrededor de los nombres de las estaciones, especialmente si tienen espacios (ej: "Pérez Bonalde").

"Nota: He notado que el set de datos proporcionado no incluye las expansiones recientes del Metro (como la estación Bello Monte o la bifurcación a Zoológico). Me he apegado estrictamente a los datos suministrados en el enunciado para garantizar la consistencia con los criterios de evaluación, pero la arquitectura data.py permite agregar estas nuevas estaciones fácilmente."