especiales = "!@#$%^&*"
pw = input("Ingresa tu contraseña: ")
errores = []

if len(pw) < 8:
    errores.append("✗ Mínimo 8 caracteres")
if not any(c.isupper() for c in pw):
    errores.append("✗ Al menos una mayúscula")
if not any(c.isdigit() for c in pw):
    errores.append("✗ Al menos un número")
if not any(c in especiales for c in pw):
    errores.append("✗ Al menos un carácter especial (!@#$%^&*)")

if not errores:
    print("✓ Contraseña segura.")
else:
    print("Criterios no cumplidos:\n" + "\n".join(errores))