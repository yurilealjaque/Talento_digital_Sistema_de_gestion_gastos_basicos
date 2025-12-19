import crud
import archivos_csv


def mostrar_menu():
    print("===== SISTEMA DE GESTIÓN DE GASTOS =====")
    print("1.- Crear Gasto")
    print("2.- Buscar Gasto por ID")
    print("3.- Editar Gasto")
    print("4.- Borrar Gasto")
    print("5.- Listar todos los gastos")
    print("6.- Guardar en CSV")
    print("7.- Cargar desde CSV")
    print("8.- Mostrar total gastado (opcional)")
    print("9.- Listar gastos por categoría")
    print("0.- Salir")


def ejecutar_menu():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            crud.crear_gasto()
        elif opcion == "2":
            crud.buscar_gasto()
        elif opcion == "3":
            crud.editar_gasto()
        elif opcion == "4":
            crud.borrar_gasto()
        elif opcion == "5":
            crud.listar_todos()
        elif opcion == "6":
            archivos_csv.guardar_csv()
        elif opcion == "7":
            archivos_csv.cargar_csv()
        elif opcion == "8":
            crud.mostrar_total()     
        elif opcion == "9":
            crud.listar_por_categoria()
        elif opcion == "0":
            break
        else:
            print("Opción no válida.")
