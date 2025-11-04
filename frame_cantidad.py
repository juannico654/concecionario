import tkinter as tk
from tkinter import messagebox
import sqlite3

class FrameCantidad(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.producto_id = None
        self.cantidad = 1

        tk.Label(self, text="Seleccionar Cantidad", font=("Arial", 16)).pack(pady=10)
        self.lbl_producto = tk.Label(self, text="", font=("Arial", 14))
        self.lbl_producto.pack(pady=5)
        self.lbl_cantidad = tk.Label(self, text="Cantidad: 1", font=("Arial", 12))
        self.lbl_cantidad.pack(pady=5)

        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="-", width=5, command=self.restar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="+", width=5, command=self.sumar).pack(side="left", padx=5)

        tk.Button(self, text="Agregar a la Orden", command=self.agregar).pack(pady=10)
        tk.Button(self, text="⬅ Volver", command=lambda: master.mostrar_frame("productos")).pack()

    def actualizar(self):
        if self.producto_id:
            conn = sqlite3.connect("concesionario.db")
            c = conn.cursor()
            c.execute("SELECT nombre, precio FROM productos WHERE id=?", (self.producto_id,))
            producto = c.fetchone()
            conn.close()
            if producto:
                nombre, precio = producto
                self.lbl_producto.config(text=f"{nombre} - ${precio:,.0f} COP")
        self.cantidad = 1
        self.lbl_cantidad.config(text="Cantidad: 1")

    def sumar(self):
        self.cantidad += 1
        self.lbl_cantidad.config(text=f"Cantidad: {self.cantidad}")

    def restar(self):
        if self.cantidad > 1:
            self.cantidad -= 1
            self.lbl_cantidad.config(text=f"Cantidad: {self.cantidad}")

    def agregar(self):
        self.master.carrito[self.producto_id] = self.master.carrito.get(self.producto_id, 0) + self.cantidad
        messagebox.showinfo("✅ Agregado", "El producto fue agregado a la orden.")
        self.master.mostrar_frame("productos")