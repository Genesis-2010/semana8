class Producto:

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        self.codigo = self._validar_texto(codigo, "El código no puede estar vacío.")
        self.nombre = self._validar_texto(nombre, "El nombre no puede estar vacío.")
        self.categoria = self._validar_texto(categoria, "La categoría no puede estar vacía.")
        self.precio = self._validar_precio(precio)

    @staticmethod
    def _validar_texto(valor: str, mensaje_error: str) -> str:
        valor = valor.strip()

        if not valor:
            raise ValueError(mensaje_error)

        return valor

    @staticmethod
    def _validar_precio(precio: float) -> float:
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")

        return precio

    def mostrar_informacion(self) -> str:
        return (
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )