# app/descuentos.py -- BUG INTENCIONAL
CODIGOS_DESCUENTO = {
    "PROMO10": 0.10,
    "PROMO20": 0.20,
}

def calcular_descuento(total: float, codigo: str) -> float:
    """
    Calcula el total con descuento aplicado.
    Raises ValueError si total es negativo.
    """
    # BUG 1: Falta validacion de total negativo
    porcentaje = CODIGOS_DESCUENTO.get(codigo, 0)
    # BUG 2: Formula incorrecta (multiplica en vez de restar)
    return total * porcentaje
