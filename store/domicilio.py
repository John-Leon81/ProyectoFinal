from store.servicio import Servicio

class Domicilio(Servicio):
    # Constructor
    def __init__(self, new_nombre, new_precio, new_descripción, new_costoDomicilio):
        super().__init__(new_nombre, new_precio, new_descripción)
        self._costoDomicilio = None
        self.set_costoDomicilio(new_costoDomicilio)

    # Getter for costoDomicilio
    def get_costoDomicilio(self):
        return self._costoDomicilio

    # Setter for costoDomicilio
    def set_costoDomicilio(self, new_costoDomicilio):
        if(new_costoDomicilio >= 0):
            self._costoDomicilio = new_costoDomicilio
        else:
            print("El costo debe ser mayor a 0")

    # Show info
    def show_info(self):
        return (super().show_info() +
                f"Costo de Domicilio: {self.get_costoDomicilio()}\n"
        )
    
    # Calculate total
    def ValorTotal(self):
        return self.get_precio() + self.get_costoDomicilio()
    