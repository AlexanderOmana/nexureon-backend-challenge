import heapq
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple
from data import METRO_LINES, TRANSFERS, COST_TRAVEL, COST_TRANSFER

@dataclass(frozen=True, order=True)
class Node:
    """
    Value Object que representa un estado en el grafo.
    Es inmutable (frozen) y ordenable.
    """
    cost: int
    station: str = field(compare=False)
    line: str = field(compare=False)
    # Lista inmutable para el path reconstruction
    path: Tuple['Node', ...] = field(default=(), compare=False)

    def __repr__(self):
        return f"{self.station} ({self.line})"

class MetroNetwork:
    def __init__(self):
        # Grafo: Diccionario de (Estación, Línea) -> Lista de (Costo, Estación_Destino, Línea_Destino)
        self._adjacency: Dict[Tuple[str, str], List[Tuple[int, str, str]]] = defaultdict(list)
        self._stations_index: Dict[str, List[str]] = defaultdict(list)
        self._build_topology()

    def _build_topology(self) -> None:
        """Construye el grafo ponderado combinando líneas y transferencias."""
        
        # 1. Construir conexiones lineales (Intra-línea)
        for line_name, stations in METRO_LINES.items():
            for i, station in enumerate(stations):
                # Registrar en índice para búsquedas rápidas
                self._stations_index[station].append(line_name)
                
                # Conectar con la siguiente estación (bidireccional)
                if i < len(stations) - 1:
                    next_station = stations[i + 1]
                    self._add_edge(station, line_name, next_station, line_name, COST_TRAVEL)

        # 2. Construir conexiones de transferencia (Inter-línea)
        for st_a, line_a, st_b, line_b in TRANSFERS:
            self._add_edge(st_a, line_a, st_b, line_b, COST_TRANSFER)

    def _add_edge(self, st_a: str, line_a: str, st_b: str, line_b: str, weight: int) -> None:
        """Helper para agregar aristas bidireccionales."""
        self._adjacency[(st_a, line_a)].append((weight, st_b, line_b))
        self._adjacency[(st_b, line_b)].append((weight, st_a, line_a))

    def find_optimal_route(self, start_station: str, end_station: str) -> Optional[Node]:
        """
        Ejecuta Dijkstra para encontrar la ruta de costo mínimo.
        Retorna el Nodo final (que contiene el historial del camino) o None.
        """
        # Validaciones de entrada (Fail Fast)
        if start_station not in self._stations_index:
            raise ValueError(f"La estación de origen '{start_station}' no existe.")
        if end_station not in self._stations_index:
            raise ValueError(f"La estación de destino '{end_station}' no existe.")

        priority_queue: List[Node] = []
        visited: Set[Tuple[str, str]] = set()

        # Inicialización: Una estación puede estar en varias líneas.
        # Agregamos todos los puntos de partida posibles con costo 0.
        for line in self._stations_index[start_station]:
            initial_node = Node(cost=0, station=start_station, line=line)
            # El path inicial incluye el nodo mismo, pero "limpio" de costo acumulado previo para visualización
            initial_node_clean = Node(cost=0, station=start_station, line=line)
            object.__setattr__(initial_node, 'path', (initial_node_clean,)) 
            heapq.heappush(priority_queue, initial_node)

        while priority_queue:
            current = heapq.heappop(priority_queue)

            # Identificador único del estado actual
            state_id = (current.station, current.line)

            if state_id in visited:
                continue
            visited.add(state_id)

            # ¿Hemos llegado?
            if current.station == end_station:
                return current

            # Explorar vecinos
            for weight, neighbor_st, neighbor_line in self._adjacency[state_id]:
                if (neighbor_st, neighbor_line) not in visited:
                    new_cost = current.cost + weight
                    
                    # Crear nodo vecino
                    # Nota: Para el historial (path), creamos nodos ligeros sin todo el historial recursivo
                    next_step = Node(cost=new_cost, station=neighbor_st, line=neighbor_line)
                    new_path = current.path + (next_step,)
                    
                    neighbor_node = Node(
                        cost=new_cost, 
                        station=neighbor_st, 
                        line=neighbor_line, 
                        path=new_path
                    )
                    heapq.heappush(priority_queue, neighbor_node)
        
        return None