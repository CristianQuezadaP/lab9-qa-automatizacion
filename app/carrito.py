# app/carrito.py
class Carrito:
    """Gestiona los articulos del carrito de compras."""

    def __init__(self):
        self._items = []

    def agregar(self, nombre: str, precio: float) -> None:
        """Agrega un articulo al carrito."""
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self._items.append({"nombre": nombre, "precio": precio})

    def cantidad(self) -> int:
        """Retorna el numero de articulos en el carrito."""
        return len(self._items)

    def total(self) -> float:
        """Retorna el precio total de todos los articulos."""
        return sum(item["precio"] for item in self._items)

    def vaciar(self) -> None:
        """Elimina todos los articulos del carrito."""
        self._items.clear()
