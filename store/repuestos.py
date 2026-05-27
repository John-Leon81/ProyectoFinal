from store.producto import Producto

class Repuesto(Producto):
    
    # Constructor
    def __init__(self, new_nombre, new_tipo, new_precio, new_stock, new_categoria):
        super().__init__(new_nombre, new_tipo, new_precio, new_stock)
        self._categoria = ""
        self.set_categoria(new_categoria)

    # Getter for categoria
    def get_categoria(self):
        return self._categoria

    # Setter for categoria
    def set_categoria(self, new_categoria):
        if(new_categoria.strip() != ""):
            self._categoria = new_categoria
        else:
            print("La categoría no puede estar vacía")

    # Show info
    def show_info(self):
        return (super().show_info() +
                f"categoría: {self.get_categoria()}\n"
        )   
    
    # Calculate total
    def ValorTotal(self):
        return self.get_precio()
    