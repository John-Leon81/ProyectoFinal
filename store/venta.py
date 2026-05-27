from store.producto import Producto
from store.cliente import Cliente

class Venta:
    
    # constructor
    def __init__(self, cliente):
        self._cliente = cliente
        self._productos = []

    # Agregar producto a la venta
    def agregar_producto(self, producto, cantidad):
        if (producto.get_stock() >= cantidad):
            self._productos.append((producto, cantidad))
            producto.set_stock(producto.get_stock() - cantidad)
        else:
            print("Stock insuficiente")

    # calcular total de la venta
    def ValorTotal(self):
        total = 0
        for producto, cantidad in self._productos:
            total += producto.get_precio() * cantidad
        return total    
    
    # mostrar factura
    def show_info(self):
        print("\n===== FACTURA DE VENTA =====")
        print(self._cliente.show_info())
        
        print("\nProductos:")
        
        for producto, cantidad in self._productos:
            print("----------------------")
            print(producto.show_info())
            print(f"Cantidad: {cantidad}")  
        
        print("----------------------")
        print(f"Total: ${self.ValorTotal()}")

    