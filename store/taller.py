from store.servicio import Servicio

class Taller(Servicio):

    # Constructor
    def __init__(self, new_nombre, new_precio, new_descripción, new_dias):
        super().__init__(new_nombre, new_precio, new_descripción)
        self._dias = None
        self.set_dias(new_dias)

    # Getter for dias
    def get_dias(self):
        return self._dias

    # Setter for dias
    def set_dias(self, new_dias):
        if(new_dias >= 0):
            self._dias = new_dias
        else:
            print("El número debe ser mayor a 0")

    # Show info
    def show_info(self):
        return (super().show_info() +
                f"Duración: {self.get_dias()} días\n"
        )
    
    # Calculate total
    def ValorTotal(self):  
        return self.get_precio()  