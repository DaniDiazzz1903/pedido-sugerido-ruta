import re
import unittest

# Patrón práctico: parte local, una @ y un dominio con al menos un punto.
PATRON_CORREO = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
)


def validar_correo(correo: str) -> bool:
    """Devuelve True si el texto tiene la forma de un correo electrónico válido.

    No comprueba que el correo exista, solo su formato.
    """
    if not isinstance(correo, str):
        return False
    correo = correo.strip()
    if ".." in correo:
        return False
    return PATRON_CORREO.match(correo) is not None


class TestValidarCorreo(unittest.TestCase):
    def test_correos_validos(self):
        self.assertTrue(validar_correo("ana@ejemplo.com"))
        self.assertTrue(validar_correo("luis.perez+ventas@tienda.com.co"))

    def test_correos_invalidos(self):
        self.assertFalse(validar_correo("anaejemplo.com"))    # sin @
        self.assertFalse(validar_correo("ana@ejemplo"))       # sin dominio final
        self.assertFalse(validar_correo("ana..p@ejemplo.com"))  # puntos dobles

    def test_valores_que_no_son_correo(self):
        self.assertFalse(validar_correo(""))
        self.assertFalse(validar_correo(None))


if __name__ == "__main__":
    unittest.main(verbosity=2)
