# Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
# Problema 1: Compromiso de sesiones de clientes
# Autora: Paula Andrea Cifuentes Pulgarin


def clasificar_compromiso(duracion, clics):
    """Clasifica el compromiso de una sesión a partir de su duración
    (en segundos) y su número de clics. Retorna 'Alto', 'Medio' o 'Bajo'."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz de sesiones e imprime el ID y la clasificación."""
    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        compromiso = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{compromiso:<15}")
    print("=" * 40)


def main():
    # Matriz: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
    sesiones = [
        [101, 240, 12],  # Alto
        [102, 45, 10],   # Bajo (duración < 60)
        [103, 150, 5],   # Medio
        [104, 200, 2],   # Bajo (clics < 3)
        [105, 90, 4],    # Medio
        [106, 181, 9],   # Alto
    ]
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
