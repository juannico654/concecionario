import tkinter as tk
import sqlite3

class FrameProductos(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.productos = []

        tk.Label(self, text="🚗 Catálogo de Carros", font=("Arial", 16)).pack(pady=10)
        self.contenedor = tk.Frame(self)
        self.contenedor.pack()

        tk.Button(self, text="🧾 Ver Orden", command=lambda: master.mostrar_frame("orden")).pack(pady=10)

    def actualizar(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()

        conn = sqlite3.connect("concesionario.db")
        c = conn.cursor()
        c.execute("SELECT * FROM productos")
        self.productos = c.fetchall()
        conn.close()

        for p in self.productos:
            pid, nombre, precio = p
            texto = f"{nombre} - ${precio:,.0f} COP"
            tk.Button(
                self.contenedor,
                text=texto,
                width=40,
                command=lambda pid=pid: self.seleccionar_producto(pid)
            ).pack(pady=5)

    def seleccionar_producto(self, pid):
        self.master.frames["cantidad"].producto_id = pid
        self.master.mostrar_frame("cantidad")