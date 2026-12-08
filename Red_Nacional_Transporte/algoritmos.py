"""
Algoritmos de búsqueda y ordenamiento.
Autor: Equipo del proyecto - Red Nacional de Transporte
"""

def busqueda_secuencial(lista_enlazada, objetivo, clave=lambda x: x):
    """Busca un elemento recorriendo la lista. Complejidad: O(n)."""
    actual = lista_enlazada.cabeza
    while actual is not None:
        if clave(actual.dato) == objetivo:
            return actual.dato
        actual = actual.siguiente
    return None


def ordenar_rutas_por_distancia(lista_enlazada):
    """
    Ordenamiento Merge Sort sobre una lista enlazada.
    Devuelve una nueva lista enlazada ordenada por distancia.
    Complejidad: O(n log n).
    """
    def dividir(cabeza):
        if cabeza is None or cabeza.siguiente is None:
            return cabeza
        lento = cabeza
        rapido = cabeza.siguiente
        while rapido is not None and rapido.siguiente is not None:
            lento = lento.siguiente
            rapido = rapido.siguiente.siguiente
        mitad = lento.siguiente
        lento.siguiente = None
        izquierda = dividir(cabeza)
        derecha = dividir(mitad)
        return mezclar(izquierda, derecha)

    def mezclar(a, b):
        dummy = type("NodoAuxiliar", (), {})()
        cola = dummy
        while a is not None and b is not None:
            if a.dato["distancia"] <= b.dato["distancia"]:
                cola.siguiente = a
                a = a.siguiente
            else:
                cola.siguiente = b
                b = b.siguiente
            cola = cola.siguiente
        cola.siguiente = a if a is not None else b
        return dummy.siguiente

    resultado = ListaResultado()
    resultado.cabeza = dividir(lista_enlazada.cabeza)
    actual = resultado.cabeza
    while actual is not None:
        resultado.tamano += 1
        actual = actual.siguiente
    return resultado


class ListaResultado:
    """Contenedor enlazado mínimo para el resultado de Merge Sort."""
    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def recorrer(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente
