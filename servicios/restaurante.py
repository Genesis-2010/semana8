from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:

    def __init__(self):
        self.productos = []
        self.clientes = []

    # ============================
    # REGISTRAR PRODUCTOS
    # ============================

    def registrar_producto(self, producto: Producto):

        for p in self.productos:
            if p.nombre.lower() == producto.nombre.lower():
                print("Error: el producto ya existe.")
                return

        self.productos.append(producto)
        print("Producto registrado correctamente.")


    # ============================
    # REGISTRAR CLIENTES
    # ============================

    def registrar_cliente(self, cliente: Cliente):

        for c in self.clientes:
            if c.id_cliente == cliente.id_cliente:
                print("Error: el cliente ya existe.")
                return

        self.clientes.append(cliente)
        print("Cliente registrado correctamente.")


    # ============================
    # LISTAR PRODUCTOS
    # ============================

    def listar_productos(self):

        if not self.productos:
            print("No existen productos registrados.")
            return

        print("\n========== PRODUCTOS ==========")

        for producto in self.productos:
            print(producto.mostrar_informacion())


    # ============================
    # LISTAR CLIENTES
    # ============================

    def listar_clientes(self):

        if not self.clientes:
            print("No existen clientes registrados.")
            return

        print("\n========== CLIENTES ==========")

        for cliente in self.clientes:
            print(cliente.mostrar_informacion())


    # ============================
    # BUSCAR PRODUCTO
    # ============================

    def buscar_producto(self, nombre):

        for producto in self.productos:

            if producto.nombre.lower() == nombre.lower():
                return producto

        return None


    # ============================
    # BUSCAR CLIENTE
    # ============================

    def buscar_cliente(self, id_cliente):

        for cliente in self.clientes:

            if cliente.id_cliente == id_cliente:
                return cliente

        return None


    # ============================
    # ELIMINAR PRODUCTO
    # ============================

    def eliminar_producto(self, nombre):

        producto = self.buscar_producto(nombre)

        if producto:

            self.productos.remove(producto)
            print("Producto eliminado correctamente.")

        else:

            print("Producto no encontrado.")


    # ============================
    # ELIMINAR CLIENTE
    # ============================

    def eliminar_cliente(self, id_cliente):

        cliente = self.buscar_cliente(id_cliente)

        if cliente:

            self.clientes.remove(cliente)
            print("Cliente eliminado correctamente.")

        else:

            print("Cliente no encontrado.")