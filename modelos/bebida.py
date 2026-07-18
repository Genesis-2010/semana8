from modelos.producto import Producto


class Bebida(Producto):

    def __init__(self, codigo: str, nombre: str, categoria: str,
                 precio: float, tamano: str):
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano = self._validar_texto(
            tamano,
            "El tamaño no puede estar vacío."
        )

    @staticmethod
    def _validar_texto(valor: str, mensaje_error: str) -> str:
        valor = valor.strip()

        if not valor:
            raise ValueError(mensaje_error)

        return valor

    def mostrar_informacion(self) -> str:
        return (
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Tamaño: {self.tamano}"
        )