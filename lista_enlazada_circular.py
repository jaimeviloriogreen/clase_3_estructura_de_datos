from typing import Generic, TypeVar

T = TypeVar("T")

class NodoCircular(Generic[T]):
    def __init__(self, dato: T) -> None:
        self.dato = dato
        self.siguiente: NodoCircular[T] | None = None


class ListaCircular(Generic[T]):
    def __init__(self) -> None:
        self.cabeza: NodoCircular[T] | None = None

    def agregar(self, dato: T):
        nuevo = NodoCircular(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza
            return

        actual: NodoCircular[T] = self.cabeza

        while actual.siguiente != self.cabeza:
            # Estoy seguro que en este punto actual no es None
            assert actual.siguiente is not None

            actual = actual.siguiente

        actual.siguiente = nuevo
        nuevo.siguiente = self.cabeza

    def mostrar(self):
        if self.cabeza is None:
            print("Lista vacía")
            return

        actual: NodoCircular[T] = self.cabeza

        while True:
            print(actual.dato, end="->")

            # Estoy seguro que en este punto actual no es None
            assert actual.siguiente is not None

            actual = actual.siguiente

            if actual == self.cabeza:
                break

        print("(vuelve al inicio)")


lista_circular = ListaCircular[str]()

lista_circular.agregar("Diomedes")
lista_circular.agregar("Eliza")
lista_circular.agregar("Dolimer")
lista_circular.agregar("Ambar")
lista_circular.agregar("Gerald")
lista_circular.mostrar()
