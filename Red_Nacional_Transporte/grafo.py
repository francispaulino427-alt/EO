"""
Grafo no dirigido ponderado para representar ciudades y conexiones.
La lista de ciudades y las listas de adyacencia son enlazadas.
Autor: Equipo del proyecto - Red Nacional de Transporte
"""
from estructuras import ListaEnlazada, Cola, Pila


class GrafoTransporte:
    def __init__(self):
        self.ciudades = ListaEnlazada()
        self.adyacencia = {}  # Diccionario: ciudad -> lista enlazada de conexiones

    def agregar_ciudad(self, ciudad):
        ciudad = ciudad.strip().title()
        if not ciudad:
            return False
        if self.buscar_ciudad(ciudad):
            return False
        self.ciudades.insertar_final(ciudad)
        self.adyacencia[ciudad] = ListaEnlazada()
        return True

    def buscar_ciudad(self, ciudad):
        objetivo = ciudad.strip().title()
        actual = self.ciudades.cabeza
        while actual is not None:
            if actual.dato.lower() == objetivo.lower():
                return actual.dato
            actual = actual.siguiente
        return None

    def agregar_conexion(self, origen, destino, distancia, costo):
        origen_real = self.buscar_ciudad(origen)
        destino_real = self.buscar_ciudad(destino)
        if origen_real is None or destino_real is None or origen_real == destino_real:
            return False
        if distancia <= 0 or costo < 0:
            return False
        if self._buscar_conexion(origen_real, destino_real):
            return False
        conexion = {"destino": destino_real, "distancia": float(distancia), "costo": float(costo)}
        inversa = {"destino": origen_real, "distancia": float(distancia), "costo": float(costo)}
        self.adyacencia[origen_real].insertar_final(conexion)
        self.adyacencia[destino_real].insertar_final(inversa)
        return True

    def _buscar_conexion(self, origen, destino):
        actual = self.adyacencia[origen].cabeza
        while actual is not None:
            if actual.dato["destino"] == destino:
                return actual.dato
            actual = actual.siguiente
        return None

    def listar_ciudades(self):
        return self.ciudades.recorrer()

    def listar_conexiones(self, ciudad):
        real = self.buscar_ciudad(ciudad)
        if real is None:
            return None
        return self.adyacencia[real].recorrer()

    def bfs(self, inicio):
        inicio_real = self.buscar_ciudad(inicio)
        if inicio_real is None:
            return None
        visitadas = {inicio_real: True}
        cola = Cola()
        recorrido = ListaEnlazada()
        cola.encolar(inicio_real)
        while not cola.esta_vacia():
            actual = cola.desencolar()
            recorrido.insertar_final(actual)
            for conexion in self.adyacencia[actual].recorrer():
                vecino = conexion["destino"]
                if vecino not in visitadas:
                    visitadas[vecino] = True
                    cola.encolar(vecino)
        return recorrido

    def dfs(self, inicio):
        inicio_real = self.buscar_ciudad(inicio)
        if inicio_real is None:
            return None
        visitadas = {inicio_real: True}
        pila = Pila()
        recorrido = ListaEnlazada()
        pila.apilar(inicio_real)
        while not pila.esta_vacia():
            actual = pila.desapilar()
            recorrido.insertar_final(actual)
            # Se invierte el orden de inserción para conservar el orden de vecinos.
            temporal = ListaEnlazada()
            for conexion in self.adyacencia[actual].recorrer():
                temporal.insertar_inicio(conexion["destino"])
            for vecino in temporal.recorrer():
                if vecino not in visitadas:
                    visitadas[vecino] = True
                    pila.apilar(vecino)
        return recorrido


    def listar_rutas_unicas(self):
        """Devuelve cada conexión una sola vez en una lista enlazada."""
        rutas = ListaEnlazada()
        for origen in self.ciudades.recorrer():
            for conexion in self.adyacencia[origen].recorrer():
                destino = conexion["destino"]
                if origen < destino:
                    rutas.insertar_final({
                        "origen": origen,
                        "destino": destino,
                        "distancia": conexion["distancia"],
                        "costo": conexion["costo"]
                    })
        return rutas

    def ruta_mas_corta(self, origen, destino):
        """Dijkstra por distancia. Complejidad: O(V^2 + E), usando selección manual."""
        inicio = self.buscar_ciudad(origen)
        fin = self.buscar_ciudad(destino)
        if inicio is None or fin is None:
            return None

        distancias = {}
        anteriores = {}
        pendientes = {}
        for ciudad in self.ciudades.recorrer():
            distancias[ciudad] = float("inf")
            pendientes[ciudad] = True
        distancias[inicio] = 0.0

        while pendientes:
            actual = None
            menor = float("inf")
            for ciudad in pendientes:
                if distancias[ciudad] < menor:
                    menor = distancias[ciudad]
                    actual = ciudad
            if actual is None or actual == fin:
                break
            del pendientes[actual]
            for conexion in self.adyacencia[actual].recorrer():
                vecino = conexion["destino"]
                if vecino in pendientes:
                    alternativa = distancias[actual] + conexion["distancia"]
                    if alternativa < distancias[vecino]:
                        distancias[vecino] = alternativa
                        anteriores[vecino] = actual

        if distancias[fin] == float("inf"):
            return None

        camino = Pila()
        actual = fin
        camino.apilar(actual)
        while actual != inicio:
            actual = anteriores[actual]
            camino.apilar(actual)
        resultado = ListaEnlazada()
        while not camino.esta_vacia():
            resultado.insertar_final(camino.desapilar())
        return {"camino": resultado, "distancia": distancias[fin]}
