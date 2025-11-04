import tkinter as tk
from database import inicializar_bd
from frame_productos import FrameProductos
from frame_cantidad import FrameCantidad
from frame_orden import FrameOrden
from frame_factura import FrameFactura

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Concesionario - Sistema de Pedidos")
        self.geometry("500x400")

        inicializar_bd()

        self.carrito = {}
        self.frames = {}

        self.frames["productos"] = FrameProductos(self)
        self.frames["cantidad"] = FrameCantidad(self)
        self.frames["orden"] = FrameOrden(self)
        self.frames["factura"] = FrameFactura(self)

        for frame in self.frames.values():
            frame.grid(row=0, column=0, sticky="nsew")

        self.mostrar_frame("productos")

    def mostrar_frame(self, nombre):
        frame = self.frames[nombre]
        frame.actualizar()
        frame.tkraise()

if __name__ == "__main__":
    app = App()
    app.mainloop()