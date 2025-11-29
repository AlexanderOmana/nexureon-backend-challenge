import argparse
import sys
from graph import MetroNetwork

def print_solution(solution_node) -> None:
    """Formatea la salida visual según requerimientos de Nexureon."""
    print("Ruta:")
    
    previous_line = None
    
    # Iterar sobre el historial guardado en el nodo final
    for step in solution_node.path:
        # Detectar transferencia para mostrar mensaje visual
        if previous_line and previous_line != step.line:
            # Solo mostrar "Transferencia" si realmente cambiamos de línea lógica
            # (Evita duplicados visuales en la primera iteración)
            print(f"\t>>> Transferencia a {step.line}")
            
        print(f"- {step.station} ({step.line})")
        previous_line = step.line
        
    print(f"\nCosto Total: {solution_node.cost} unidades")

def main():
    parser = argparse.ArgumentParser(description="Desafío Backend: Metro de Caracas")
    parser.add_argument("origen", help="Estación de Origen")
    parser.add_argument("destino", help="Estación de Destino")
    
    args = parser.parse_args()

    try:
        network = MetroNetwork()
        result = network.find_optimal_route(args.origen, args.destino)

        if result:
            print(f"mi_programa \"{args.origen}\" \"{args.destino}\"")
            print_solution(result)
        else:
            print("❌ No se encontró una ruta viable entre las estaciones.")
            sys.exit(1)

    except ValueError as e:
        print(f"⚠️ Error de Validación: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"🔥 Error Inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()