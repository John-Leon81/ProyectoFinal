from store.producto import Producto

class Bicicleta(Producto):

    # Constructor
    def __init__(self, new_nombre, new_tipo, new_precio, new_stock, new_referencia, new_modelo):
        super().__init__(new_nombre, new_tipo, new_precio, new_stock)
        self._referencia = ""
        self.set_referencia(new_referencia)
        self._modelo = ""
        self.set_modelo(new_modelo)

    # Getter for referencia
    def get_referencia(self):
        return self._referencia

    # Setter for referencia
    def set_referencia(self, new_referencia):
        if(new_referencia.strip() != ""):
            self._referencia = new_referencia
        else:
            print("La referencia no puede estar vacía")

    # Getter for modelo
    def get_modelo(self):
        return self._modelo
    
    # Setter for modelo
    def set_modelo(self, new_modelo):   
        if(new_modelo >= 0):
            self._modelo = new_modelo
        else:
            print("El modelo no puede ser negativo") 
      
    # Show info
    def show_info(self):
            return (super().show_info() +
            f"referencia: {self.get_referencia()}\n"
            f"modelo: {self.get_modelo()}\n"
                )
    
    # Calculate total
    def ValorTotal(self):
        return self.get_precio()
