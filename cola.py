"""
Una cola es una estructura de datos lineal en la que los elementos se insertan por un extremo llamado final y se eliminan por el otro extremo llamado frente. Sigue el principio FIFO (First In, First Out), es decir, el primer elemento en entrar es el primero en salir.
"""
from typing import Generic, TypeVar

T = TypeVar("T")

class Nodo(Generic[T]):
    def __init__(self, dato: T) -> None:
        self.dato: T = dato
        self.siguiente: Nodo[T] | None = None


class Cola(Generic[T]):
    def __init__(self) -> None:
        self.frente: Nodo[T] | None = None
        self.final: Nodo[T] | None = None

    def enqueue(self, dato: T):
        """Encolar (Enqueue): Añade un elemento al final de la línea."""

        nuevo = Nodo(dato)

        if self.frente is None:
            self.frente = nuevo
            self.final = nuevo
            return

        # Estoy seguro que en este punto self.final no es None
        assert self.final is not None

        self.final.siguiente = nuevo
        self.final = nuevo

    def dequeue(self):
        """Desencolar (Dequeue): Elimina el elemento que lleva más tiempo en la fila."""
        if self.frente is None:
            raise IndexError("La cola está vacía")

        dato = self.frente.dato
        self.frente = self.frente.siguiente

        if self.frente is None:
            self.final = None

        return dato

    def esta_vacia(self) -> bool:
        return self.frente is None


cola = Cola[str]()

# El orden de registro ocurre según el orden en que se ejecutan las instrucciones, de arriba hacia abajo.

cola.enqueue("Carlos")  # ['Carlos']
cola.enqueue("Pablo")  # ['Carlos', 'Pablo']
cola.enqueue("José")  # ['Carlos', 'Pablo', 'José']

# 'Carlos' -> Primer elemento en entrar es el primero en salir
print(cola.dequeue())
