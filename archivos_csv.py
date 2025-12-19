import crud
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
archivo_csv = BASE_DIR / "gastos.csv"


def guardar_csv(archivo=archivo_csv):
    gastos = crud.obtener_todos_gastos()
    if not gastos:
        print("No hay gastos para guardar.")
        return

    try:
        with open(archivo, "w", encoding="utf-8") as f:
            for gasto in gastos:
                id_gasto = next(iter(gasto.keys()))
                datos = gasto[id_gasto]
                f.write(
                    f"{id_gasto};{datos['descripcion']};{datos['categoria']};{datos['monto']};{datos['fecha']}\n"
                )
        print("Archivo guardado con éxito.")
    except OSError:
        print("Error al escribir el archivo.")


def cargar_csv(archivo=archivo_csv):
    nuevos = []
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()
            if not lineas:
                print("Archivo vacío.")
                return

            for linea in lineas:
                id_gasto, descripcion, categoria, monto, fecha = linea.strip().split(";")

                nuevos.append({
                    str(id_gasto): {
                        "descripcion": descripcion,
                        "categoria": categoria,
                        "monto": float(monto),
                        "fecha": fecha
                    }
                })

        crud.cargar_todos_gastos(nuevos)
        print("Archivo cargado exitosamente.")

    except FileNotFoundError:
        print("El archivo no existe.")
    except OSError:
        print("Error al leer el archivo.")
    except ValueError:
        print("Archivo con formato inválido (líneas mal construidas).")
