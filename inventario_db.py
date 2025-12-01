import sqlite3

def conectar_bd(ruta="inventario.db"):
    """
    Conecta (o crea) la base de datos en la ruta indicada y devuelve la conexión.
    """
    return sqlite3.connect(ruta)

def crear_tabla(conexion):
    """
    Crea la tabla productos con las columnas requeridas si no existe.
    Columnas: id, nombre, descripcion, cantidad, precio, categoria, stock
    """
    cursor = conexion.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT,
            stock INTEGER DEFAULT 0
        )
    ''')
    conexion.commit()

def insertar_producto_bd(conexion, nombre, descripcion, cantidad, precio, categoria=None, stock=0):
    """
    Inserta un nuevo producto en la tabla productos.
    """
    cursor = conexion.cursor()
    cursor.execute('''
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria, stock)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (nombre, descripcion, cantidad, precio, categoria, stock))
    conexion.commit()
    return cursor.lastrowid

def obtener_productos_bd(conexion):
    """
    Devuelve todos los productos como lista de tuplas.
    """
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM productos')
    return cursor.fetchall()

def buscar_producto_por_id_bd(conexion, producto_id):
    """
    Busca un producto por su ID (devuelve una tupla o None).
    """
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM productos WHERE id = ?', (producto_id,))
    return cursor.fetchone()

def buscar_productos_por_nombre_bd(conexion, termino):
    """
    Busca productos cuyo nombre contenga el término (case-insensitive).
    """
    cursor = conexion.cursor()
    like = f"%{termino}%"
    cursor.execute('SELECT * FROM productos WHERE nombre LIKE ?', (like,))
    return cursor.fetchall()

def buscar_productos_por_categoria_bd(conexion, categoria):
    """
    Busca productos por categoría exacta (case-insensitive).
    """
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM productos WHERE LOWER(categoria) = LOWER(?)', (categoria,))
    return cursor.fetchall()

def actualizar_producto_bd(conexion, producto_id, nombre, descripcion, cantidad, precio, categoria, stock):
    """
    Actualiza todos los campos editables de un producto identificado por su ID.
    """
    cursor = conexion.cursor()
    cursor.execute('''
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?, stock = ?
        WHERE id = ?
    ''', (nombre, descripcion, cantidad, precio, categoria, stock, producto_id))
    conexion.commit()
    return cursor.rowcount  # número de filas afectadas

def actualizar_stock_bd(conexion, producto_id, nuevo_stock):
    """
    Actualiza sólo el campo stock de un producto.
    """
    cursor = conexion.cursor()
    cursor.execute('UPDATE productos SET stock = ? WHERE id = ?', (nuevo_stock, producto_id))
    conexion.commit()
    return cursor.rowcount

def eliminar_producto_bd(conexion, producto_id):
    """
    Elimina un producto por su ID.
    """
    cursor = conexion.cursor()
    cursor.execute('DELETE FROM productos WHERE id = ?', (producto_id,))
    conexion.commit()
    return cursor.rowcount

def obtener_productos_bajo_cantidad_bd(conexion, umbral):
    """
    Devuelve productos cuya 'cantidad' es menor o igual al umbral.
    (REQUISITO: reporte con base en 'cantidad', no en 'stock')
    """
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM productos WHERE cantidad <= ?', (umbral,))
    return cursor.fetchall()

def cerrar_bd(conexion):
    """Cierra la conexión a la base de datos."""
    conexion.close()
