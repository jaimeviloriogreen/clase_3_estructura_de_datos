from typing import Generic, TypeVar

T = TypeVar("T")


class NodoDoble(Generic[T]):
    """Nodo para una lista enlazada doble"""

    def __init__(self, dato: T) -> None:
        self.dato = dato
        self.siguiente: NodoDoble[T] | None = None
        self.anterior: NodoDoble[T] | None = None


class ListaEnlazadaDoble(Generic[T]):
    """Lista enlazada doble"""

    def __init__(self) -> None:
        self.cabeza: NodoDoble[T] | None = None
        self.cola: NodoDoble[T] | None = None

    # Fíjate que aquí ni siquiera necesitamos recorrer la lista.
    def agregar(self, dato: T):
        nuevo = NodoDoble(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
            return

        # Estoy seguro que self.cola ya no es None
        assert self.cola is not None

        self.cola.siguiente = nuevo
        nuevo.anterior = self.cola
        self.cola = nuevo

    # Es exactamente igual.
    def mostrar_adelante(self):
        actual = self.cabeza

        while actual is not None:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente
        print(None)

    # Ahora es mucho más simple.
    def mostrar_atras(self) -> None:
        actual = self.cola

        while actual is not None:
            print(actual.dato, end=" <- ")
            actual = actual.anterior

        print(None)


ld = ListaEnlazadaDoble[str]()

ld.agregar("Carlos")
ld.agregar("María")
ld.agregar("José")
ld.agregar("Pablo")
ld.agregar("Ryan")

# ld.mostrar_adelante()
ld.mostrar_atras()
