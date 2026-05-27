class Cliente:
    
    def __init__(self, new_nombre, new_correo, new_telefono):
        self.nombre = new_nombre
        self.correo = new_correo
        self.telefono = new_telefono
        
        self.set_nombre(new_nombre)
        self.set_correo(new_correo) 
        self.set_telefono(new_telefono)

    #getter for nombre
    def get_nombre(self):
        return self.nombre
    
    #setter for nombre
    def set_nombre(self, new_nombre):
        if(new_nombre.strip() != ""):
            self.nombre = new_nombre
        else:   
            print("El nombre no puede estar vacío") 

    #getter for correo  
    def get_correo(self):
        return self.correo  
    
    #setter for correo
    def set_correo(self, new_correo):
        if(new_correo.strip() != ""):
            self.correo = new_correo
        else:   
            print("El correo no puede estar vacío") 
    
    #getter for telefono
    def get_telefono(self):
        return self.telefono        
    
    #setter for telefono
    def set_telefono(self, new_telefono):
        if(new_telefono.strip() != ""):
            self.telefono = new_telefono
        else:   
            print("El teléfono no puede estar vacío")
    

    def show_info(self):
        return (f"Cliente: {self.nombre}, Correo: {self.correo}, Teléfono: {self.telefono}")