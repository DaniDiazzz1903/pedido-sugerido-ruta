import re

def validar_correo(correo: str) -> bool:
    """Valida si una cadena tiene el formato básico de un correo electrónico."""
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(patron, correo))

# --- Pruebas ---
# 1. Correo válido estándar
assert validar_correo("usuario.prueba+1@dominio.com") is True, "Error en prueba 1"

# 2. Correo inválido (falta el símbolo @)
assert validar_correo("usuario.dominio.com") is False, "Error en prueba 2"

# 3. Correo inválido (extensión de dominio demasiado corta o inexistente)
assert validar_correo("usuario@dominio.c") is False, "Error en prueba 3"

print("Todas las pruebas pasaron correctamente.")
