# ==========================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA
# FASE 5 - EVALUACIÓN FINAL POA
# PROBLEMA 3 - AUDITORÍA DE INVENTARIO
# ==========================================

# Matriz del inventario
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 7, 7],
    ["A005", "Auriculares", 2, 6]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Encabezado
print("========================================")
print("     REPORTE DE REABASTECIMIENTO")
print("========================================")

# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamado a la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar información
    print("\nCódigo del artículo:", codigo)
    print("Nombre del artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo requerido:", stock_minimo)
    print("Cantidad exacta a pedir:", cantidad_pedir)

print("\nFin del reporte.")