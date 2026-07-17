"""
Una pila es una estructura de datos lineal en la que los elementos se agregan y eliminan únicamente por un extremo llamado tope. Sigue el principio LIFO (Last In, First Out), es decir, el último elemento en entrar es el primero en salir.
"""

from typing import Generic, TypeVar

T = TypeVar("T")

class Nodo(Generic[T]):
    def __init__(self, dato: T) -> None:
        self.dato = dato
        self.siguinete: Nodo[T] | None = None

class Pila(Generic[T]):
    def __init__(self) -> None:
        self.tope: Nodo[T] | None = None

    def push(self, dato: T):
        nuevo = Nodo(dato)
        nuevo.siguinete = self.tope
        self.tope = nuevo

    def pop(self):
        if self.tope is None:
            raise IndexError("La lista está vacía")

        dato = self.tope.dato
        self.tope = self.tope.siguinete

        return dato

    def esta_vacia(self) -> bool:
        return self.tope is None


pila = Pila[str]()

pila.push("Ambar")  # ['Ambar']
pila.push("Diomedes")  # ['Ambar','Diomedes']
pila.push("Gerald")  # ['Ambar', 'Diomedes', 'Gerald']

# 'Gerald' -> último elemento en entrar es el primero en salir
print(pila.pop())
