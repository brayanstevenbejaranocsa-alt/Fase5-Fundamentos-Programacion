
# Problema 3: Control de inventario
# Fase 5 - Evaluación Final POA

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


def mostrar_inventario(inventario):
    print("\n========== INFORME DE INVENTARIO ==========")
    print("Artículo\t\tStock actual\tStock mínimo\tCantidad a pedir")
    print("----------------------------------------------------------")

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{nombre}\t\t{stock_actual}\t\t{stock_minimo}\t\t{cantidad}")

    print("==========================================================")


def main():
    # Matriz con cinco artículos de inventario
    inventario = [
        ["A001", "Teclado", 8, 15],
        ["A002", "Mouse", 20, 10],
        ["A003", "Monitor", 3, 8],
        ["A004", "Cable", 12, 12],
        ["A005", "Audifonos", 4, 6]
    ]

    mostrar_inventario(inventario)


# Ejecutar programa
if __name__ == "__main__":
    main()


