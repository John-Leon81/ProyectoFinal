#from store.producto import Producto
from store.bicicleta import Bicicleta
from store.repuestos import Repuesto
from store.ropa import Ropa
from store.taller import Taller
from store.domicilio import Domicilio
from store.cliente import Cliente
from store.venta import Venta
#from store.servicio import Servicio
from store.ordenServicio import OrdenServicio

catalogo = []
clientes = []
ventas = []

def show_menu():
    print("\n STORE")
    print("1. Agregar bicicleta")
    print("2. Agregar repuesto")
    print("3. Agregar ropa")
    print("4. Agregar servicio taller")
    print("5. Agregar servicio domicilio")
    print("6. Agregar cliente")
    print("7. Mostrar catalogo")
    print("8. Mostrar clientes")
    print("9. Crear venta")
    print("10. Exit")


def agregar_bicicleta():
    marca = input("Ingrese la marca de la bicicleta: ")
    tipo = input("Ingrese el tipo de la bicicleta: ")
    precio = float(input("Ingrese el precio de la bicicleta: "))
    stock = int(input("Ingrese el stock de la bicicleta: "))
    modelo = input("Ingrese el modelo de la bicicleta: ")
    año = int(input("Ingrese el año de la bicicleta: "))

    bicicleta = Bicicleta(marca, tipo, precio, stock, modelo, año)
    catalogo.append(bicicleta)
    print("Bicicleta agregada al catalogo")

def agregar_repuesto():
    nombre = input("Ingrese el nombre del repuesto: ")
    tipo = input("Ingrese el tipo del repuesto: ")
    precio = float(input("Ingrese el precio del repuesto: "))
    stock = int(input("Ingrese el stock del repuesto: "))
    categoria = input("Ingrese la categoría del repuesto: ")

    repuesto = Repuesto(nombre, tipo, precio, stock, categoria)
    catalogo.append(repuesto)
    print("Repuesto agregado al catalogo")

def agregar_ropa():
    nombre = input("Ingrese el nombre de la ropa: ")
    tipo = input("Ingrese el tipo de la ropa: ")
    precio = float(input("Ingrese el precio de la ropa: "))
    stock = int(input("Ingrese el stock de la ropa: "))
    talla = input("Ingrese la talla de la ropa: ")

    ropa = Ropa(nombre, tipo, precio, stock, talla)
    catalogo.append(ropa)
    print("Ropa agregada al catalogo")


def agregar_servicioTaller():
    nombre = input("Ingrese el nombre del servicio: ")
    precio = float(input("Ingrese el precio del servicio: "))
    descripcion = input("Ingrese la descripción del servicio: ")
    dias = int(input("Ingrese la cantidad de días para el servicio: "))

    taller = Taller(nombre, precio, descripcion, dias)
    catalogo.append(taller)
    print("Servicio agregado al catalogo")

def agregar_servicioDomicilio():
    nombre = input("Ingrese el nombre del servicio: ")
    precio = float(input("Ingrese el precio del servicio: "))
    descripcion = input("Ingrese la descripción del servicio: ")
    costo_domicilio = float(input("Ingrese el costo de domicilio para el servicio: "))

    domicilio = Domicilio(nombre, precio, descripcion, costo_domicilio)
    catalogo.append(domicilio)
    print("Servicio agregado al catalogo")


def agregar_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    email = input("Ingrese el email del cliente: ")
    telefono = input("Ingrese el número de teléfono: ")

    cliente = Cliente(nombre, email, telefono)
    clientes.append(cliente)
    print("Cliente agregado a la lista de clientes")

def mostrar_catalogo():
    print("\nCatalogo de productos y servicios:")
    for item in catalogo:
        print("----------------------")
        print(item.show_info())
    print("----------------------")

def mostrar_clientes():
    print("\nLista de clientes:")
    for cliente in clientes:
        print("----------------------")
        print(cliente.show_info())
    print("----------------------")

# creaar venta
def crear_venta():
    print("\nCrear venta")
    
    clienteEmail = input("Ingrese el email del cliente: ")
    buscarCliente = None

    for cliente in clientes:
        if(cliente.get_correo() == clienteEmail):
            buscarCliente = cliente
            break

    if( buscarCliente is None):
        print("Cliente no existe")
        return
    
    venta = Venta(buscarCliente)

    agregar_producto = "si"

    while (agregar_producto == "si"):
        nombreProducto = input("Ingrese el nombre del producto o servicio: ")
        productoEncontrado = None

        for item in catalogo:
            if(item.get_nombre() == nombreProducto):
                productoEncontrado = item
                break
        
        if(productoEncontrado is None):
            print("Producto o servicio no encontrado")
            return
        
        else:
            cantidad = int(input("Ingrese la cantidad: "))
            venta.agregar_producto(productoEncontrado, cantidad)
            print("Producto o servicio agregado a la venta")
        
        agregar_producto = input("¿Desea agregar otro producto o servicio? (si/no): ")
    
    total = venta.ValorTotal()
    print(f"Total de la venta: ${total}")

    ventas.append(venta)
    print("Venta creada exitosamente")

    venta.show_info()

opcion = 0

while(opcion != 10):
    show_menu()
    opcion = int(input("Seleccione una opción (1-10): "))

    if opcion == 1:
        agregar_bicicleta()
    elif opcion == 2:
        agregar_repuesto()
    elif opcion == 3:
        agregar_ropa()
    elif opcion == 4:
        agregar_servicioTaller()
    elif opcion == 5:
        agregar_servicioDomicilio()
    elif opcion == 6:
        agregar_cliente()
    elif opcion == 7:
        mostrar_catalogo()
    elif opcion == 8:
        mostrar_clientes()
    elif opcion == 9:
        crear_venta()
    elif opcion == 10:
        print("Saliendo del programa...")
    else:
        print("Opción no válida, por favor intente de nuevo.")




# Create a product
#product1 = Producto("Trek", "MTB", 5000000, 12)
#product2 = Producto("Specialized", "Ruta", 7000000, 9)
#bicicleta1 = Bicicleta("Trek", "MTB", 5000000, 12, "Remedy 9", 2020)
#bicicleta2 = Bicicleta("Specialized", "Ruta", 7000000, 9, "5777ABC", 2022)
#repuesto1 = Repuesto("Cadena", "MTB", 150000, 20,"12 velocidades")
#ropa1 = Ropa("Casco", "MTB", 20000, 50, "L")
#servicio1 = Taller("Taller", 100000, "Matenimiento de suspensiones", 2)
#servicio2 = Domicilio("Domicilio", 50000, "Reparación frenos hidraulicos", 10000)

# crear cliente
#cliente1 = Cliente("Juan", "juan.perez@email.com", "123456789")

# crear venta
#venta1 = Venta(cliente1)
#venta1.agregar_producto(bicicleta1, 1)
#venta1.agregar_producto(repuesto1, 1)   
#venta1.agregar_producto(ropa1, 1)

#print(f"Total de la venta: {venta1.ValorTotal()}")
# mostrar factura de venta
#venta1.show_info()

#crear orden de servicio
#orden1 = OrdenServicio(cliente1)
#orden1.agregar_servicio(servicio1)
#orden1.agregar_servicio(servicio2)

# mostrar orden de servicio
#orden1.show_info()





# Show product info
#print("producto 1 info:")
#print(product1.show_info())  
  
#print("producto 2 info:")
#print(product2.show_info())  

#print("bicicleta 1 info:")
#print(bicicleta1.show_info())

#print("bicicleta 2 info:")
#print(bicicleta2.show_info())

#print("repuesto 1 info:")
#print(repuesto1.show_info())    

#print("ropa 1 info:")
#print(ropa1.show_info())    

#print("servicio 1 info:")
#print(servicio1.show_info())    

#print("servicio 2 info:")
#print(servicio2.show_info())
