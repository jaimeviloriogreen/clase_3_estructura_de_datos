# Introducción al concepto Nodo y ejemplo manual de las listas enlazadas simples
from typing import Generic, TypeVar

T = TypeVar("T")

class Nodo(Generic[T]):
    def __init__(self, dato: T) -> None:
        self.dato: T = dato
        self.siguiente: Nodo[T] | None = None


# Enlazar de forma manual
n1 = Nodo(10)  # Cabeza de mi lista
n2 = Nodo(20)
n3 = Nodo(30)

n1.siguiente = n2
n2.siguiente = n3

# Recorrido manual
# print(n1.dato, end="->")
# print(n1.siguiente.dato, end="->")
# print(n2.siguiente.dato, end="->")
# print(None)

# Recorrido dentro de un bucle
nodo_actual = n1

while nodo_actual is not None:
    print(nodo_actual.dato, end="->")
    nodo_actual = nodo_actual.siguiente

print(None)
