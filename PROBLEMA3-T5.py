# MATRIZ DEL INVENTARIO
inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 12, 12],
    [105, "USB", 1, 5]
]

# FUNCIÓN PARA CALCULAR LA CANTIDAD A PEDIR
def pedido(actual, minimo):

    if actual < minimo:
        return minimo - actual

    else:
        return 0

# FUNCIÓN
def pedido(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0


# MATRIZ (LISTA VACÍA)
inventario = []

# CANTIDAD DE ARTÍCULOS
n = int(input("¿Cuántos artículos desea ingresar?: "))

# LLENAR LA MATRIZ CON DATOS DEL USUARIO
for i in range(n):
    print("\nArtículo", i + 1)

    codigo = int(input("Código: "))
    nombre = input("Nombre: ")
    actual = int(input("Stock actual: "))
    minimo = int(input("Stock mínimo: "))

    # GUARDAR EN LA MATRIZ
    inventario.append([codigo, nombre, actual, minimo])


# MOSTRAR RESULTADOS
print("\nLISTA DE PEDIDOS")
print("--------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    actual = articulo[2]
    minimo = articulo[3]

    cantidad = pedido(actual, minimo)

    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad)
    print("--------------------------")
# TÍTULO DEL REPORTE
print("LISTA DE PEDIDOS")
print("--------------------------")


# RECORRER LA MATRIZ
for articulo in inventario:

    nombre = articulo[1]
    actual = articulo[2]
    minimo = articulo[3]

    # LLAMAR LA FUNCIÓN
    cantidad = pedido(actual, minimo)

    # MOSTRAR RESULTADO
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad)
    print("--------------------------")