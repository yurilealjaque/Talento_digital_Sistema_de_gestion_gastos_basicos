from validaciones import (
    validar_descripcion,
    validar_categoria,
    validar_monto,
    validar_fecha,
    validar_id,
)

gastos = []  # lista de dicts: [{"1": {...}}, {"2": {...}}]


def buscar_indice_por_id(id_gasto):
    id_str = str(id_gasto)
    for indice, gasto in enumerate(gastos):
        if id_str in gasto:
            return indice
    return -1


def obtener_gasto_por_id(id_gasto):
    indice = buscar_indice_por_id(id_gasto)
    if indice == -1:
        return None
    return gastos[indice][str(id_gasto)]


def obtener_siguiente_id():
    if not gastos:
        return 1
    max_id = max(int(next(iter(g.keys()))) for g in gastos)
    return max_id + 1


# CREATE
def crear_gasto():
    try:
        descripcion = validar_descripcion(input("Descripción del gasto: "))
        categoria = validar_categoria(input("Categoría (ej: comida, transporte): ")).lower()
        monto = validar_monto(input("Monto: "))
        fecha = validar_fecha(input("Fecha (YYYY-MM-DD): "))

        nuevo_id = obtener_siguiente_id()
        gasto = {
            str(nuevo_id): {
                "descripcion": descripcion,
                "categoria": categoria,
                "monto": monto,
                "fecha": fecha,
            }
        }
        gastos.append(gasto)
        print(f"Gasto creado con ID: {nuevo_id}")

    except ValueError as e:
        print(f"Error: {e}")


# READ ALL
def listar_todos():
    if not gastos:
        print("No hay gastos registrados.")
        return

    for gasto in gastos:
        id_gasto = next(iter(gasto.keys()))
        datos = gasto[id_gasto]
        print("==============================")
        print(f"ID: {id_gasto}")
        print(f"Descripción: {datos['descripcion']}")
        print(f"Categoría:   {datos['categoria']}")
        print(f"Monto:       {datos['monto']}")
        print(f"Fecha:       {datos['fecha']}")


# READ BY ID
def buscar_gasto():
    try:
        id_gasto = validar_id(input("Ingrese el ID del gasto a buscar: "))
        datos = obtener_gasto_por_id(id_gasto)

        if datos is None:
            print("El gasto no existe.")
            return

        print("==============================")
        print(f"ID: {id_gasto}")
        print(f"Descripción: {datos['descripcion']}")
        print(f"Categoría:   {datos['categoria']}")
        print(f"Monto:       {datos['monto']}")
        print(f"Fecha:       {datos['fecha']}")

    except ValueError as e:
        print(f"Error: {e}")


# UPDATE
def editar_gasto():
    try:
        id_gasto = validar_id(input("Ingrese el ID del gasto a editar: "))
        indice = buscar_indice_por_id(id_gasto)

        if indice == -1:
            print("No existe un gasto con ese ID.")
            return

        datos = gastos[indice][str(id_gasto)]

        print("Deje en blanco para mantener el valor actual.")
        print(f"Descripción actual: {datos['descripcion']}")
        print(f"Categoría actual:   {datos['categoria']}")
        print(f"Monto actual:       {datos['monto']}")
        print(f"Fecha actual:       {datos['fecha']}")

        nueva_desc = input("Nueva descripción: ")
        nueva_cat = input("Nueva categoría: ")
        nuevo_monto = input("Nuevo monto: ")
        nueva_fecha = input("Nueva fecha (YYYY-MM-DD): ")

        if nueva_desc.strip():
            datos["descripcion"] = validar_descripcion(nueva_desc)
        if nueva_cat.strip():
            datos["categoria"] = validar_categoria(nueva_cat)
        if nuevo_monto.strip():
            datos["monto"] = validar_monto(nuevo_monto)
        if nueva_fecha.strip():
            datos["fecha"] = validar_fecha(nueva_fecha)

        print("Gasto editado correctamente.")

    except ValueError as e:
        print(f"Error: {e}")


# DELETE
def borrar_gasto():
    try:
        id_gasto = validar_id(input("Ingrese el ID del gasto a borrar: "))
        indice = buscar_indice_por_id(id_gasto)

        if indice == -1:
            print("No existe un gasto con ese ID.")
            return

        confirm = input(f"¿Seguro que quiere borrar el gasto ID {id_gasto}? (s/n): ").strip().lower()
        if confirm == "s":
            gastos.pop(indice)
            print("Gasto eliminado.")
        elif confirm == "n":
            print("Borrado cancelado.")
        else:
            print("Opción no válida.")

    except ValueError as e:
        print(f"Error: {e}")


def obtener_todos_gastos():
    return gastos


def cargar_todos_gastos(nuevos_gastos):
    global gastos
    gastos = list(nuevos_gastos)


# EXTRA (opcional pero útil)
def mostrar_total():
    total = sum(g[next(iter(g.keys()))]["monto"] for g in gastos) if gastos else 0
    print(f"Total gastado: {total}")


def listar_por_categoria():
    categoria = input("Ingrese la categoría a filtrar: ").strip().lower() 
    encontrados = False

    for gasto in gastos:
        id_gasto = next(iter(gasto.keys()))
        datos = gasto[id_gasto]

        if datos["categoria"].strip().lower() == categoria:
            encontrados = True
            print("==============================")
            print(f"ID: {id_gasto}")
            print(f"Descripción: {datos['descripcion']}")
            print(f"Categoría:   {datos['categoria']}")
            print(f"Monto:       {datos['monto']}")
            print(f"Fecha:       {datos['fecha']}")

    if not encontrados:
        print("No hay gastos con esa categoría.")
