class Cliente:

    def __init__(self, identificacion: str, nombre: str, correo: str):
        self.identificacion = self._validar_texto(
            identificacion,
            "La identificación no puede estar vacía."
        )
        self.nombre = self._validar_texto(
            nombre,
            "El nombre no puede estar vacío."
        )
        self.correo = self._validar_correo(correo)

    @staticmethod
    def _validar_texto(valor: str, mensaje_error: str) -> str:
        valor = valor.strip()

        if not valor:
            raise ValueError(mensaje_error)

        return valor

    @staticmethod
    def _validar_correo(correo: str) -> str:
        correo = correo.strip()

        if not correo:
            raise ValueError("El correo no puede estar vacío.")

        if "@" not in correo or "." not in correo:
            raise ValueError("El correo no es válido.")

        return correo

    def mostrar_informacion(self) -> str:
        return (
            f"ID: {self.identificacion} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )