import tkinter as tk
from tkinter import messagebox
import sqlite3

class FrameOrden(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master

        tk.Label(self, text="🧾 Tu Orden", font=("Arial", 16)).pack(pady=10)
        self.contenedor = tk.Frame(self)
        self.contenedor.pack()

        tk.Button(self, text="Confirmar Orden", command=self.confirmar_orden).pack(pady=10)
        tk.Button(self, text="⬅ Volver", command=lambda: master.mostrar_frame("productos")).pack()

    def actualizar(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()

        if not self.master.carrito:
            tk.Label(self.contenedor, text="No hay productos en la orden").pack()
            return

        conn = sqlite3.connect("concesionario.db")
        c = conn.cursor()
        total = 0

        for pid, cantidad in self.master.carrito.items():
            c.execute("SELECT nombre, precio FROM productos WHERE id=?", (pid,))
            producto = c.fetchone()
            if producto:
                nombre, precio = producto
                subtotal = precio * cantidad
                total += subtotal
                tk.Label(self.contenedor, text=f"{nombre} x{cantidad} = ${subtotal:,.0f} COP").pack()

        conn.close()
        tk.Label(self.contenedor, text=f"TOTAL: ${total:,.0f} COP", font=("Arial", 14, "bold")).pack(pady=10)

    def confirmar_orden(self):
        if not self.master.carrito:
            messagebox.showwarning("Atención", "No hay productos para confirmar.")
            return

        conn = sqlite3.connect("concesionario.db")
        c = conn.cursor()
        total = 0
        for pid, cantidad in self.master.carrito.items():
            c.execute("SELECT precio FROM productos WHERE id=?", (pid,))
            precio = c.fetchone()[0]
            total += precio * cantidad

        c.execute("INSERT INTO ordenes (total, estado) VALUES (?, ?)", (total, "En proceso"))
        orden_id = c.lastrowid

        for pid, cantidad in self.master.carrito.items():
            c.execute("SELECT precio FROM productos WHERE id=?", (pid,))
            precio = c.fetchone()[0]
            subtotal = precio * cantidad
            c.execute("INSERT INTO detalle_orden (orden_id, producto_id, cantidad, subtotal) VALUES (?, ?, ?, ?)",
                      (orden_id, pid, cantidad, subtotal))

        conn.commit()
        conn.close()

        self.master.frames["factura"].orden_id = orden_id
        self.master.carrito.clear()
        self.master.mostrar_frame("factura")