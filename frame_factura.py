import tkinter as tk
import sqlite3

class FrameFactura(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.orden_id = None

        tk.Label(self, text="📄 Factura", font=("Arial", 16)).pack(pady=10)
        self.lbl_info = tk.Label(self, text="", font=("Arial", 14))
        self.lbl_info.pack(pady=20)

        tk.Button(self, text="Volver al Catálogo", command=lambda: master.mostrar_frame("productos")).pack(pady=10)

    def actualizar(self):
        if self.orden_id:
            conn = sqlite3.connect("concesionario.db")
            c = conn.cursor()
            c.execute("SELECT total, estado FROM ordenes WHERE id=?", (self.orden_id,))
            orden = c.fetchone()
            conn.close()

            if orden:
                total, estado = orden
                self.lbl_info.config(text=f"ID Pedido: #{self.orden_id}\nTotal: ${total:,.0f} COP\nEstado: {estado}")