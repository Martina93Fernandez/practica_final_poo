#funciones para la interfaz de consola:
from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.mascota import Perro
from clases.mascota import Gato
from clases.producto import Producto
from clases.venta import Venta


def registrar_mascota():
    tipo = input("ingrese el tipo de mascota (Gato/Perro):  ").strip().lower() #strp saca los espacion adelante y atras
    nombre = input("ingrese el nombre de la mascota:  ")
    edad = int(input("ingrese la edad de la mascota:  "))
    salud = input("ingrese el estado de salud de la mascota:  ")
    precio = float(input("ingrese el precio de la mascota:  "))

    if tipo == "perro":
        raza = input("ingrese la raza del perro:  ")
        nivel_de_energia = input("ingrese el nivel de energía del perro (bajo/medio/alto):  ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == "gato":        
        raza = input("ingrese la raza del gato:  ")
        independencia = input("ingrese el nivel de independencia del gato (bajo/medio/alto):  ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("tipo de mascota no válido.")
        return None
    
    return mascota

def registrar_clinte():
    nombre = input("ingrese el nombre del cliente:  ")
    direccion = input("ingrese la dirección del cliente:  ")
    telefono = input("ingrese el teléfono del cliente:  ")
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto():
    nombre =input("ingrese el nombre del producto:  ")
    categoria = input("ingrese la categoría del producto:  ")
    precio = float(input("ingrese el precio del producto:  ")) 
    cantidad = int(input("ingrese la cantidad del producto:  "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto

def registrar_venta(clientes ,inventario):
    nombre_cliente = input("ingrese el nombre del cliente:  ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("cliente no encontrado.")
        return
    
    productos = []
    while True:
        nombre_producto =input("nombre del producto (deje vacío para terminar):  ")
        if not nombre_producto:
            break
        producto_encontrado = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
        if producto_encontrado:
            productos.append(producto_encontrado)
        else:
            print("producto no encontrado en el inventario.")
    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("venta registrada exitosamente.")
    else:
        print("no se han agregado productos a la venta.")

def mostrar_menu():
    print("\n--- Menú de la Tienda de Mascotas ---")
    print("1. Registrar mascota")
    print("2. Registrar cliente")
    print("3. Registrar producto")
    print("4. Registrar venta")
    print("5. Mostrar informacion acerca de mascotas")
    print("6. Mostrar informacion acerca de clientes")
    print("7. Mostrar informacion acerca de productos")   
    print("8. Generar alerta de inventario")
    print("9. Salir")


def main():
    mascotas = []
    clientes = []
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción:  ")

        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("mascota registrada exitosamente.")
        elif opcion == "2":
            cliente = registrar_clinte()
            clientes.append(cliente)
            print("cliente registrado exitosamente.")
        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("producto registrado exitosamente.")
        elif opcion == "4":
            registrar_venta(clientes, inventario)
        elif opcion == "5":
            for mascota in mascotas:
                print(mascota.mostrar_informacion())
                if isinstance(mascota, Perro) or isinstance(mascota, Gato):
                    print(mascota.mostrar_caracteristicas())
        elif opcion == "6":
            for cliente in clientes:
                print(cliente.mostrar_informacion())
        elif opcion == "7":
            for producto in inventario.lista_de_productos:
                print(f"Producto: {producto.nombre}, Precio: ${producto.precio}, Cantidad: {producto.cantidad}")
        elif opcion == "8":
            umbral_minimo = int(input("ingrese el umbral mínimo para generar alertas de inventario:  "))
            alerta = inventario.generar_alerta(umbral_minimo)
            print(alerta)
        elif opcion == "9":
            print("saliendo del programa. ¡hasta luego!")
            break
        else:
            print("opción no válida. por favor, seleccione una opción del menú.")


if __name__ == "__main__":
    main()