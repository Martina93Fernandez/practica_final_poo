class Inventario:
    def __init__(self):
        self.lista_de_productos = []

    def agregar_producto(self,producto):
        self.lista_de_productos.append(producto)

    def actualizar_inventario(self,producto,cantidad):
        for p in self.lista_de_productos:
            if p.nombre == producto.nombre:
                p.actualizar_cantidad(cantidad)

    def generar_alerta(self,umbral_minimo):
        alertas = [p.nombre for p in self.lista_de_productos if p.cantidad < umbral_minimo]
        return f"productos por debajo del umbral mínimo: {', '.join(alertas)}" if alertas else "todos los productos están por encima del umbral mínimo"