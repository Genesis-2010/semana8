from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("\n========================================")
    print("       SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def solicitar_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def solicitar_precio() -> float:
    while True:
        try:
            precio = float(input("Precio: "))

            if precio <= 0:
                print("El precio debe ser mayor a 0.")
                continue

            return precio

        except ValueError:
            print("Ingrese un precio válido.")


# =====================================
# REGISTRAR PRODUCTO
# =====================================

def registrar_producto(restaurante: Restaurante) -> None:
    try:

        producto = Producto(
            solicitar_texto("Código: "),
            solicitar_texto("Nombre: "),
            solicitar_texto("Categoría: "),
            solicitar_precio()
        )

        # Registro de un objeto Producto
        restaurante.registrar_producto(producto)

    except ValueError as error:
        print(error)


# =====================================
# REGISTRAR BEBIDA
# =====================================

def registrar_bebida(restaurante: Restaurante) -> None:
    try:

        bebida = Bebida(
            solicitar_texto("Código: "),
            solicitar_texto("Nombre: "),
            solicitar_texto("Categoría: "),
            solicitar_precio(),
            solicitar_texto("Tamaño: ")
        )

        # LSP/OCP:
        # Bebida hereda de Producto y puede utilizar
        # el mismo método de registro sin modificarlo.
        restaurante.registrar_producto(bebida)

    except ValueError as error:
        print(error)


# =====================================
# REGISTRAR CLIENTE
# =====================================

def registrar_cliente(restaurante: Restaurante) -> None:
    try:

        cliente = Cliente(
            solicitar_texto("Identificación: "),
            solicitar_texto("Nombre: "),
            solicitar_texto("Correo: ")
        )

        restaurante.registrar_cliente(cliente)

    except ValueError as error:
        print(error)


# =====================================
# LISTAR PRODUCTOS
# =====================================

def listar_productos(restaurante: Restaurante) -> None:

    print("\n----- PRODUCTOS -----")
    restaurante.listar_productos()


# =====================================
# LISTAR CLIENTES
# =====================================

def listar_clientes(restaurante: Restaurante) -> None:

    print("\n----- CLIENTES -----")
    restaurante.listar_clientes()


# =====================================
# PROGRAMA PRINCIPAL
# =====================================

def main() -> None:

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = solicitar_texto("Seleccione una opción: ")

        if opcion == "1":

            registrar_producto(restaurante)

        elif opcion == "2":

            registrar_bebida(restaurante)

        elif opcion == "3":

            registrar_cliente(restaurante)

        elif opcion == "4":

            listar_productos(restaurante)

        elif opcion == "5":

            listar_clientes(restaurante)

        elif opcion == "6":

            print("\nGracias por utilizar el sistema.")
            print("¡Hasta pronto!")
            break

        else:

            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()