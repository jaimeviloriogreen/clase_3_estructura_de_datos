# Introducción las Listas Enlazadas
from typing import Generic, TypeVar

T = TypeVar("T")

class Nodo(Generic[T]):
    """Nodo para una lista enlazada simple"""

    def __init__(self, dato: T) -> None:
        self.dato: T = dato
        self.siguiente: Nodo[T] | None = None

class ListaEnlazada(Generic[T]):
    """Lista enlazada simple"""

    def __init__(self) -> None:
        self.cabeza: Nodo[T] | None = None

    def agregar(self, dato: T):
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            return

        # A partir del segundo valor que se introduce
        actual = self.cabeza

        while actual.siguiente:
            actual = actual.siguiente

        actual.siguiente = nuevo

    def mostrar(self):
        actual = self.cabeza
        # Pregunta lo siguiente: ¿actual no estaá vacío? -> Si, tiene un valor
        while actual is not None:
            print(actual.dato, end="->")
            actual = actual.siguiente
        print(None)

l1 = ListaEnlazada[str]()

l1.agregar("Diomedes")
l1.agregar("Ambar")
l1.agregar("Eliza")
l1.agregar("Cristhoper")
l1.agregar("Gerald")

l1.mostrar()
