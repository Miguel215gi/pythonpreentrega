# lista para almacenar datos  (lista + menú + validaciones)

productos = []  #producto {"nombre": str, "precio": float, "cantidad": int}

def pedir_texto(mensaje):
    """Pide texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("No puede estar vacío. Intentá de nuevo.")

def pedir_float(mensaje):
    """Pide un número flotante >= 0."""
    while True:
        valor = input(mensaje).strip()
        try:
            n = float(valor)
            if n < 0:
                print("Debe ser un número >= 0.")
            else:
                return n
        except ValueError:
            print("Ingresá un número válido (ej. 19.99).")

def pedir_int(mensaje):
    """Pide un entero >= 0."""
    while True:
        valor = input(mensaje).strip()
        try:
            n = int(valor)
            if n < 0:
                print(" Debe ser un entero >= 0.")
            else:
                return n
        except ValueError:
            print(" Ingresá un entero válido (ej. 3).")

def agregar_producto():
    nombre = pedir_texto("Nombre del producto: ")
    precio = pedir_float("Precio: ")
    cantidad = pedir_int("Cantidad: ")
    productos.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    print(f" Producto agregado: {nombre}")

def visualizar_productos():
    if not productos:
        print(" No hay productos cargados.")
        return
    print("\n Lista de productos:")
    print("-" * 40)
    for i, p in enumerate(productos, start=1):
        print(f"{i}. {p['nombre']} | Precio: ${p['precio']:.2f} | Cantidad: {p['cantidad']}")
    print("-" * 40)

def buscar_producto():
    if not productos:
        print(" No hay productos para buscar.")
        return
    termino = pedir_texto("Ingresá nombre o parte del nombre a buscar: ").lower()
    hallados = [p for p in productos if termino in p["nombre"].lower()]
    if not hallados:
        print(" No se encontraron coincidencias.")
    else:
        print("\n Resultados de la búsqueda:")
        for i, p in enumerate(hallados, start=1):
            print(f"{i}. {p['nombre']} | Precio: ${p['precio']:.2f} | Cantidad: {p['cantidad']}")

def eliminar_producto():
    if not productos:
        print(" No hay productos para eliminar.")
        return
    visualizar_productos()
    print("Podés eliminar por número de la lista o por nombre exacto.")
    opcion = pedir_texto("Ingresá número o nombre: ")

    # Intento por número
    if opcion.isdigit():
        idx = int(opcion) - 1
        if 0 <= idx < len(productos):
            borrado = productos.pop(idx)
            print(f" Eliminado: {borrado['nombre']}")
        else:
            print("Número fuera de rango.")
        return

    # Si no es número, intento por nombre exacto 
    nombre = opcion.lower()
    for i, p in enumerate(productos):
        if p["nombre"].lower() == nombre:
            borrado = productos.pop(i)
            print(f" Eliminado: {borrado['nombre']}")
            break
    else:
        print(" No se encontró un producto con ese nombre.")

def mostrar_menu():
    print("""
===== MENÚ =====
1) Agregar producto
2) Visualizar productos
3) Buscar producto
4) Eliminar producto
5) Salir
""")
    

# Bucle principal (el programa continúa hasta elegir salir)
while True:
    mostrar_menu()
    opcion = input("Elegí una opción (1-5): ").strip()

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        visualizar_productos()
    elif opcion == "3":
        buscar_producto()
    elif opcion == "4":
        eliminar_producto()
    elif opcion == "5":
        print("1 ¡Hasta luego!")
        break
    else:
        print("Opción inválida. Elegí entre 1 y 5.")