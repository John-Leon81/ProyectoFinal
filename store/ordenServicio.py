from store.cliente import Cliente
from store.servicio import Servicio

class OrdenServicio:
    
    # constructor
    def __init__(self, cliente):
         self.cliente = cliente
         self.servicios = []
    
    # agregar servicio a la orden de servicio
    def agregar_servicio(self, servicio):
        self.servicios.append(servicio)
    
    # calcular total de la orden de servicio
    def ValorTotal(self):
        total = 0
        for servicio in self.servicios:
            total += servicio.ValorTotal()
        return total    
    
    def show_info(self):
        print("\n===== ORDEN DE SERVICIO =====")
        print(self.cliente.show_info())
        
        print("\nServicios:")
        
        for servicio in self.servicios:
            print("----------------------")
            print(servicio.show_info())
        
        print("----------------------")
        print(f"Total: ${self.ValorTotal()}")   

