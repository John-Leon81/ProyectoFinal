class Producto:

    # Constructor
    def __init__(self, new_nombre, new_tipo, new_precio, new_stock):
        self._nombre = None
        self._tipo = None
        self._precio = None
        self._stock = None

        self.set_nombre(new_nombre)
        self.set_tipo(new_tipo)
        self.set_precio(new_precio)
        self.set_stock(new_stock)

    # Getter for nombre
    def get_nombre(self):
        return self._nombre

    # Setter for nombre
    def set_nombre(self, new_nombre):
        if(new_nombre.strip() != ""):
            self._nombre = new_nombre
        else:   
            print("El nombre no puede estar vacío")

    # Getter for tipo
    def get_tipo(self):
        return self._tipo

    # Setter for tipo
    def set_tipo(self, new_tipo):
        if(isinstance(new_tipo, str) and new_tipo.strip() != ""):
            self._tipo = new_tipo
        else:
            print("El tipo no puede estar vacío")

    # Getter for precio
    def get_precio(self):
        return self._precio

    # Setter for precio
    def set_precio(self, new_precio):
        if(new_precio > 0):
            self._precio = new_precio
        else:
            print("El precio debe ser mayor que 0")
           
    
    # Getter for stock
    def get_stock(self):
        return self._stock

    # Setter for stock
    def set_stock(self, new_stock):
        if(new_stock >= 0):
            self._stock = new_stock
        else:
            print("El stock debe ser un número no negativo")


    # Show info
    def show_info(self):
        return (f"Producto: {self.get_nombre()}, {self.get_tipo()}\n"
                f"precio: {self.get_precio()}\n"
                #f"stock: {self.get_stock()}\n"
        )

    # Calculate total
    def ValorTotal(self):
        return self.get_precio()
    