import sqlite3

def inicializar_bd():
    conn = sqlite3.connect("concesionario.db")
    c = conn.cursor()

    # Crear tablas
    c.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            precio INTEGER
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS ordenes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total INTEGER,
            estado TEXT
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS detalle_orden (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            orden_id INTEGER,
            producto_id INTEGER,
            cantidad INTEGER,
            subtotal INTEGER,
            FOREIGN KEY (orden_id) REFERENCES ordenes(id),
            FOREIGN KEY (producto_id) REFERENCES productos(id)
        )
    """)

    # Insertar productos iniciales si no existen
    c.execute("SELECT COUNT(*) FROM productos")
    if c.fetchone()[0] == 0:
        productos = [
            ("Toyota Corolla", 95000000),
            ("Mazda CX-5", 130000000),
            ("BMW M3", 380000000)
        ]
        c.executemany("INSERT INTO productos (nombre, precio) VALUES (?, ?)", productos)
        conn.commit()

    conn.close()