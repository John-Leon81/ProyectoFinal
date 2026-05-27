class Servicio:

    #constructor
    def __init__(self, new_nombre, new_precio, new_descripción):
        self._nombre = None
        self._precio = None
        self._descripción = None

        self.set_nombre(new_nombre)
        self.set_precio(new_precio)
        self.set_descripción(new_descripción)

    # Getter for nombre 
    def get_nombre(self):
        return self._nombre
    
    # Setter for nombre
    def set_nombre(self, new_nombre):
        if(new_nombre.strip() != ""):
            self._nombre = new_nombre
        else:   
            print("El nombre no puede estar vacío")
                
    def get_precio(self):
        return self._precio

    # Setter for precio
    def set_precio(self, new_precio):
        if(new_precio >= 0):
            self._precio = new_precio
        else:
            print("El precio no puede ser negativo")

    
    # Getter for descripción
    def get_descripción(self):
        return self._descripción            

    # Setter for descripción
    def set_descripción(self, new_descripción):
        if(new_descripción.strip() != ""):
            self._descripción = new_descripción
        else:   
            print("La descripción no puede estar vacía")  

  
    # Show info
    def show_info(self):
        return (f"Servicio: {self.get_nombre()},\n"
                f"Precio: {self.get_precio()}\n"
                f"Descripción: {self.get_descripción()}\n"
        )

    # Calculate total
    def ValorTotal(self):
        return self.get_precio()