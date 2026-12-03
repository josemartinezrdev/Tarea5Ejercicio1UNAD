sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 180, 9],
    ["C006", 300, 15],
]


def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Duración':<10}{'Clics':<8}{'Nivel':<8}")
    print("-" * 40)

    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:<10}{clics:<8}{nivel:<8}")

    print("=" * 40)


mostrar_informe(sesiones)