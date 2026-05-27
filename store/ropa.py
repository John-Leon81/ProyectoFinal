from store.producto import Producto

class Ropa(Producto):

    # Constructor
    def __init__(self, new_nombre, new_tipo, new_precio, new_stock, new_talla):
        super().__init__(new_nombre, new_tipo, new_precio, new_stock)
        self._talla = ""
        self.set_talla(new_talla)

    # Getter for talla
    def get_talla(self):
        return self._talla

    # Setter for talla
    def set_talla(self, new_talla):
        if(new_talla.strip() != ""):
            self._talla = new_talla
        else:
            print("La talla no puede estar vacía")

    # Show info
    def show_info(self):
        return (super().show_info() +
                f"talla: {self.get_talla()}\n"
        )   
    
    # Calculate total
    def ValorTotal(self):
        return self.get_precio()