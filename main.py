from inventario_db import conectar_bd, crear_tabla
from productos import *

"""
Muestra el menú principal y gestiona la interacción con el usuario.
"""

def mostrar_menu():
    print("\n=====        🛒 MENÚ DE OPCIONES        =====\n")
    print("1. ✍ Agregar Producto")
    print("2. 📖 Listar Productos")
    print("3. 🔎 Buscar Producto")
    print("4. ✏ Actualizar Producto")
    print("5. 🔧 Actualizar Stock")
    print("6. ❌ Eliminar Producto")
    print("7. ⚠ Reporte: Productos con cantidad baja")
    print("\n8. 👋 Salir\n")

"""
Función principal que ejecuta el programa.
"""

def main():
    conexion = conectar_bd()
    crear_tabla(conexion)

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            agregar_producto(conexion)
        elif opcion == "2":
            listar_productos(conexion)
        elif opcion == "3":
            buscar_producto(conexion)
        elif opcion == "4":
            actualizar_producto(conexion)
        elif opcion == "5":
            actualizar_stock_interfaz(conexion)
        elif opcion == "6":
            eliminar_producto_interfaz(conexion)
        elif opcion == "7":
            reporte_bajo_cantidad(conexion)
        elif opcion == "8":
            print("Fin del programa. 👋")
            break
        else:
            print("Opción inválida. Por favor, elegí una opción del 1 al 8.")

    cerrar_bd(conexion)

if __name__ == "__main__":
    main()
