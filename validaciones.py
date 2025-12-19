from datetime import datetime

def validar_texto(texto, campo="texto", min_len=2):
    texto = texto.strip()
    if len(texto) < min_len:
        raise ValueError(f"{campo} debe tener al menos {min_len} caracteres")
    return texto


def validar_descripcion(descripcion):
    return validar_texto(descripcion, campo="Descripción", min_len=2)


def validar_categoria(categoria):
    return validar_texto(categoria, campo="Categoría", min_len=2)


def validar_monto(monto):
    monto = monto.strip().replace(",", ".")
    try:
        valor = float(monto)
    except ValueError:
        raise ValueError("Monto debe ser un número (ej: 2500 o 2500.50)")

    if valor <= 0:
        raise ValueError("Monto debe ser mayor que 0")

    return valor




def validar_fecha(fecha):
    fecha = fecha.strip()
    try:
        # Valida formato y también que la fecha exista
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Fecha inválida. Use formato YYYY-MM-DD (ej: 2025-12-18)")
    return fecha



def validar_id(id_gasto):
    id_gasto = id_gasto.strip()
    if not id_gasto.isdigit():
        raise ValueError("ID debe ser numérico")
    valor = int(id_gasto)
    if valor <= 0:
        raise ValueError("ID debe ser mayor que 0")
    return valor
