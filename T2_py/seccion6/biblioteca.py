# ============================================================
#   SISTEMA DE GESTIÓN DE BIBLIOTECA
#   Sección 6: Mini-Taller Integrador
# ============================================================

# ── Base de datos en memoria ─────────────────────────────────
biblioteca = []
contador_id = 1  # ID autoincremental


# ── 1. AGREGAR LIBRO ─────────────────────────────────────────
def agregar_libro():
    global contador_id
    print("\n📚 AGREGAR NUEVO LIBRO")
    print("-" * 30)

    titulo = input("Título: ").strip()
    autor  = input("Autor: ").strip()

    while True:
        try:
            anio = int(input("Año de publicación: "))
            if anio <= 1900:
                print("⚠️  El año debe ser mayor a 1900. Intenta de nuevo.")
            else:
                break
        except ValueError:
            print("⚠️  Ingresa un año numérico válido.")

    libro = {
        "id":          contador_id,
        "titulo":      titulo,
        "autor":       autor,
        "anio":        anio,
        "disponible":  True
    }
    biblioteca.append(libro)
    contador_id += 1
    print(f"✅ Libro '{titulo}' agregado con ID {libro['id']}.")


# ── 2. MOSTRAR LIBROS ────────────────────────────────────────
def mostrar_libros():
    print("\n📖 CATÁLOGO DE LIBROS")
    print("-" * 60)
    if not biblioteca:
        print("  No hay libros registrados.")
        return
    for libro in biblioteca:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"  ID: {libro['id']} - '{libro['titulo']}' "
              f"({libro['autor']}, {libro['anio']}) [{estado}]")


# ── 3. BUSCAR LIBRO ──────────────────────────────────────────
def buscar_libro():
    print("\n🔍 BUSCAR LIBRO")
    print("-" * 30)
    termino = input("Buscar por título o autor: ").strip().lower()

    resultados = [
        l for l in biblioteca
        if termino in l["titulo"].lower() or termino in l["autor"].lower()
    ]

    if not resultados:
        print("  No se encontraron coincidencias.")
    else:
        print(f"\n  Se encontraron {len(resultados)} resultado(s):")
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"  ID: {libro['id']} - '{libro['titulo']}' "
                  f"({libro['autor']}, {libro['anio']}) [{estado}]")


# ── 4. PRESTAR LIBRO ─────────────────────────────────────────
def prestar_libro():
    print("\n📤 PRESTAR LIBRO")
    print("-" * 30)
    try:
        id_libro = int(input("ID del libro a prestar: "))
    except ValueError:
        print("⚠️  ID no válido.")
        return

    for libro in biblioteca:
        if libro["id"] == id_libro:
            if not libro["disponible"]:
                print(f"❌ El libro '{libro['titulo']}' ya está prestado.")
            else:
                libro["disponible"] = False
                print(f"✅ Libro '{libro['titulo']}' prestado correctamente.")
            return

    print("❌ No se encontró un libro con ese ID.")


# ── 5. DEVOLVER LIBRO ────────────────────────────────────────
def devolver_libro():
    print("\n📥 DEVOLVER LIBRO")
    print("-" * 30)
    try:
        id_libro = int(input("ID del libro a devolver: "))
    except ValueError:
        print("⚠️  ID no válido.")
        return

    for libro in biblioteca:
        if libro["id"] == id_libro:
            if libro["disponible"]:
                print(f"⚠️  El libro '{libro['titulo']}' ya estaba disponible.")
            else:
                libro["disponible"] = True
                print(f"✅ Libro '{libro['titulo']}' devuelto correctamente.")
            return

    print("❌ No se encontró un libro con ese ID.")


# ── 6. ELIMINAR LIBRO ────────────────────────────────────────
def eliminar_libro():
    print("\n🗑️  ELIMINAR LIBRO")
    print("-" * 30)
    try:
        id_libro = int(input("ID del libro a eliminar: "))
    except ValueError:
        print("⚠️  ID no válido.")
        return

    for libro in biblioteca:
        if libro["id"] == id_libro:
            if not libro["disponible"]:
                print(f"❌ No se puede eliminar '{libro['titulo']}': está prestado.")
            else:
                biblioteca.remove(libro)
                print(f"✅ Libro '{libro['titulo']}' eliminado correctamente.")
            return

    print("❌ No se encontró un libro con ese ID.")


# ── 7. LIBROS POR AUTOR ──────────────────────────────────────
def libros_por_autor():
    print("\n👤 LIBROS POR AUTOR")
    print("-" * 30)
    autor = input("Nombre del autor: ").strip().lower()

    resultados = [l for l in biblioteca if autor in l["autor"].lower()]

    if not resultados:
        print("  No se encontraron libros de ese autor.")
    else:
        print(f"\n  Libros de '{autor.title()}':")
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"  ID: {libro['id']} - '{libro['titulo']}' "
                  f"({libro['anio']}) [{estado}]")


# ── 8. ESTADÍSTICAS ──────────────────────────────────────────
def estadisticas():
    print("\n📊 ESTADÍSTICAS DEL SISTEMA")
    print("-" * 30)
    total       = len(biblioteca)
    disponibles = sum(1 for l in biblioteca if l["disponible"])
    prestados   = total - disponibles

    print(f"  Total de libros   : {total}")
    print(f"  Libros disponibles: {disponibles}")
    print(f"  Libros prestados  : {prestados}")


# ── 9. EXPORTAR A TXT ────────────────────────────────────────
def exportar_a_txt():
    print("\n💾 EXPORTAR BIBLIOTECA")
    print("-" * 30)
    if not biblioteca:
        print("  No hay libros para exportar.")
        return

    with open("biblioteca.txt", "w", encoding="utf-8") as f:
        f.write("CATÁLOGO DE BIBLIOTECA\n")
        f.write("=" * 60 + "\n\n")
        for libro in biblioteca:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            f.write(f"ID: {libro['id']} - '{libro['titulo']}' "
                    f"({libro['autor']}, {libro['anio']}) [{estado}]\n")

    print("✅ Biblioteca exportada a 'biblioteca.txt'.")


# ── MENÚ PRINCIPAL ───────────────────────────────────────────
def menu_principal():
    opciones = {
        "1": ("Agregar libro",        agregar_libro),
        "2": ("Mostrar todos",        mostrar_libros),
        "3": ("Buscar libro",         buscar_libro),
        "4": ("Prestar libro",        prestar_libro),
        "5": ("Devolver libro",       devolver_libro),
        "6": ("Eliminar libro",       eliminar_libro),
        "7": ("Libros por autor",     libros_por_autor),
        "8": ("Estadísticas",         estadisticas),
        "9": ("Exportar a .txt",      exportar_a_txt),
        "0": ("Salir",                None),
    }

    while True:
        print("\n" + "=" * 40)
        print("   📚  SISTEMA DE BIBLIOTECA")
        print("=" * 40)
        for key, (nombre, _) in opciones.items():
            print(f"  {key}) {nombre}")
        print("=" * 40)

        op = input("Elige una opción: ").strip()

        if op == "0":
            print("\n👋 ¡Hasta luego!\n")
            break
        elif op in opciones:
            opciones[op][1]()
        else:
            print("⚠️  Opción no válida. Intenta de nuevo.")


# ── PUNTO DE ENTRADA ─────────────────────────────────────────
if __name__ == "__main__":
    menu_principal()