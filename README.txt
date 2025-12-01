----- Gestión de Productos – Proyecto Final -----

Este proyecto es un sistema de gestión de productos desarrollado en Python, utilizando SQLite como base de datos local.

----- Funcionalidades principales -----

✔ Registrar nuevos productos
✔ Listar todos los productos
✔ Buscar por ID, nombre o categoría
✔ Actualizar todos los datos de un producto
✔ Actualizar stock rápidamente
✔ Eliminar productos por ID
✔ Reporte de productos con cantidad baja

----- Estructura del proyecto -----

- main.py		|  Menú principal
- productos.py	|  Lógica de manejo de productos (alta, baja, búsqueda, actualización)
- inventario_db.py	|  Conexión a SQLite y funciones CRUD
- validaciones.py	|  Funciones de validación de datos
- inventario.db	|  Base de datos (se crea automáticamente)

Ejecutar con:
python main.py