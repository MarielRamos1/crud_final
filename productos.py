from inventario_db import *
from validaciones import *

"""
Muestra los datos del producto.
"""

def mostrar_producto(producto):
    if not producto:
        print("Producto no encontrado.")
        return
    print(f"ID: {producto[0]}, Nombre: {producto[1]}, Descripción: {producto[2]}, Cantidad: {producto[3]}, Precio: {producto[4]}, Categoría: {producto[5]}, Stock: {producto[6]}")

""" 
Agrega un nuevo producto a la base de datos solicitando datos al usuario.
"""

def agregar_producto(conexion):
    print("\n--- ALTA PRODUCTO ---")
    nombre = validar_texto(input("Nombre: "), "Nombre")
    descripcion = validar_opcional_texto(input("Descripción (opcional): "))
    cantidad = validar_int(input("Cantidad: "), "Cantidad", mínimo=0)
    precio = validar_float(input("Precio: "), "Precio", mínimo=0.0)
    categoria = validar_opcional_texto(input("Categoría: "))
    stock = validar_int(input("Stock (dejar vacío para 1): ") or "0", "Stock", mínimo=1)

    insertar_producto_bd(conexion, nombre, descripcion, cantidad, precio, categoria, stock)
    print(f"✅ Producto '{nombre}' agregado correctamente.")

"""
Muestra todos los productos registrados hasta el momento.
"""

def listar_productos(conexion):
    print("\n--- LISTA DE PRODUCTOS ---")
    productos = obtener_productos_bd(conexion)
    if productos:
        for producto in productos:
            mostrar_producto(producto)
    else:
        print("No hay productos registrados.")

"""
Busca productos por ID, nombre o categoría.
"""

def buscar_producto(conexion):
    print("\n--- BUSCAR PRODUCTO ---")
    print("1. Buscar por ID\n2. Buscar por nombre\n3. Buscar por categoría\n4. Volver")
    opcion = input("Elegí: ").strip()

    if opcion == "1":
        producto_id = validar_int(input("ID del producto: "), "ID", mínimo=1)
        producto = buscar_producto_por_id_bd(conexion, producto_id)
        mostrar_producto(producto)
    elif opcion == "2":
        termino = validar_texto(input("Término de búsqueda (nombre): "), "Término")
        resultados = buscar_productos_por_nombre_bd(conexion, termino)
        if resultados:
            for p in resultados:
                mostrar_producto(p)
        else:
            print("No se encontraron productos con ese término en el nombre.")
    elif opcion == "3":
        categoria = validar_texto(input("Categoría: "), "Categoría")
        resultados = buscar_productos_por_categoria_bd(conexion, categoria)
        if resultados:
            for p in resultados:
                mostrar_producto(p)
        else:
            print("No se encontraron productos en esa categoría.")
    else:
        return
    
"""
Actualiza todos los campos de un producto identificado por ID solo si el usuario lo requiere. Puede dejar campos en blanco para mantener los valores actuales.
"""

def actualizar_producto(conexion):
    print("\n--- ACTUALIZAR PRODUCTO ---")
    producto_id = validar_int(input("ID del producto a actualizar: "), "ID", mínimo=1)
    existente = buscar_producto_por_id_bd(conexion, producto_id)
    if not existente:
        print("❌ No existe un producto con ese ID.")
        return

    print("Dejar en blanco para mantener el valor actual.")
    nombre = input(f"Nombre [{existente[1]}]: ").strip() or existente[1]
    descripcion = input(f"Descripción [{existente[2]}]: ").strip() or existente[2]
    cantidad_input = input(f"Cantidad [{existente[3]}]: ").strip()
    cantidad = validar_int(cantidad_input, "Cantidad", mínimo=0) if cantidad_input != "" else existente[3]
    precio_input = input(f"Precio [{existente[4]}]: ").strip()
    precio = validar_float(precio_input, "Precio", mínimo=0.0) if precio_input != "" else existente[4]
    categoria_input = input(f"Categoría [{existente[5]}]: ").strip()
    categoria = categoria_input if categoria_input != "" else existente[5]
    stock_input = input(f"Stock [{existente[6]}]: ").strip()
    stock = validar_int(stock_input, "Stock", mínimo=0) if stock_input != "" else existente[6]

    filas = actualizar_producto_bd(conexion, producto_id, nombre, descripcion, cantidad, precio, categoria, stock)
    if filas:
        print("✅ Producto actualizado correctamente.")
    else:
        print("❌ No se pudo actualizar el producto.")

"""
Actualiza sólo el stock de un producto identificado por ID.
"""

def actualizar_stock_interfaz(conexion):
    print("\n--- ACTUALIZAR STOCK ---")
    producto_id = validar_int(input("ID del producto: "), "ID", mínimo=1)
    existente = buscar_producto_por_id_bd(conexion, producto_id)
    if not existente:
        print("❌ No existe un producto con ese ID.")
        return
    nuevo_stock = validar_int(input(f"Nuevo stock (actual {existente[6]}): "), "Stock", mínimo=0)
    filas = actualizar_stock_bd(conexion, producto_id, nuevo_stock)
    if filas:
        print("✅ Stock actualizado.")
    else:
        print("❌ No se pudo actualizar el stock.")

"""
Elimina un producto por ID con confirmación.
"""

def eliminar_producto_interfaz(conexion):
    print("\n--- ELIMINAR PRODUCTO ---")
    producto_id = validar_int(input("ID del producto a eliminar: "), "ID", mínimo=1)
    existente = buscar_producto_por_id_bd(conexion, producto_id)
    if not existente:
        print("❌ No existe un producto con ese ID.")
        return
    mostrar_producto(existente)
    confirm = input("¿Confirmás eliminar este producto? (s/n): ").strip().lower()
    if confirm == "s":
        filas = eliminar_producto_bd(conexion, producto_id)
        if filas:
            print("✅ Producto eliminado.")
        else:
            print("❌ No se pudo eliminar el producto.")

"""
Reporte de productos cuya 'cantidad' sea <= a la cantidad ingresada por el usuario.
"""

def reporte_bajo_cantidad(conexion):
    print("\n--- REPORTE: PRODUCTOS CON CANTIDAD BAJA ---")
    umbral = validar_int(input("Ingrese el umbral de cantidad: "), "Umbral", mínimo=0)
    resultados = obtener_productos_bajo_cantidad_bd(conexion, umbral)
    if resultados:
        for p in resultados:
            mostrar_producto(p)
    else:
        print("No hay productos con cantidad menor o igual a la cantidad especificada.")
