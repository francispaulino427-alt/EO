"""
Aplicación de consola: Red Nacional de Transporte.
Autor: Equipo del proyecto - Red Nacional de Transporte
"""

from estructuras import ListaEnlazada, Pila, Cola
from grafo import GrafoTransporte
from algoritmos import busqueda_secuencial, ordenar_rutas_por_distancia


def cargar_datos_demo(grafo, historial, solicitudes):
    """Carga datos iniciales para facilitar las pruebas y demostraciones."""
    ciudades = ("Santo Domingo", "La Romana", "San Pedro de Macorís",
                "Higüey", "Santiago", "La Vega", "Bonao")
    for ciudad in ciudades:
        grafo.agregar_ciudad(ciudad)

    conexiones = (
        ("Santo Domingo", "San Pedro de Macorís", 70, 250),
        ("San Pedro de Macorís", "La Romana", 25, 100),
        ("La Romana", "Higüey", 40, 150),
        ("Santo Domingo", "Bonao", 85, 300),
        ("Bonao", "La Vega", 45, 160),
        ("La Vega", "Santiago", 35, 130),
        ("Santo Domingo", "Santiago", 155, 550),
        ("San Pedro de Macorís", "Higüey", 55, 200),
    )
    for origen, destino, distancia, costo in conexiones:
        grafo.agregar_conexion(origen, destino, distancia, costo)

    historial.apilar("Sistema iniciado")
    solicitudes.encolar("Solicitud de transporte: Santo Domingo - Santiago")


def mostrar_ciudades(grafo):
    print("\n--- CIUDADES REGISTRADAS ---")
    for ciudad in grafo.listar_ciudades():
        print(f"- {ciudad}")


def registrar_ciudad(grafo, historial):
    nombre = input("Nombre de la ciudad: ").strip()
    if grafo.agregar_ciudad(nombre):
        print("Ciudad registrada correctamente.")
        historial.apilar(f"Se registró la ciudad {nombre.title()}")
    else:
        print("No se pudo registrar. Verifique que el nombre no esté vacío o repetido.")


def registrar_conexion(grafo, historial):
    origen = input("Ciudad de origen: ")
    destino = input("Ciudad de destino: ")
    try:
        distancia = float(input("Distancia en kilómetros: "))
        costo = float(input("Costo estimado del transporte (RD$): "))
    except ValueError:
        print("Error: distancia y costo deben ser valores numéricos.")
        return
    if grafo.agregar_conexion(origen, destino, distancia, costo):
        print("Conexión registrada en ambos sentidos.")
        historial.apilar(f"Conexión agregada: {origen} - {destino}")
    else:
        print("No se pudo registrar. Revise las ciudades, valores o si la conexión ya existe.")


def consultar_conexiones(grafo):
    ciudad = input("Ciudad que desea consultar: ")
    conexiones = grafo.listar_conexiones(ciudad)
    if conexiones is None:
        print("La ciudad no está registrada.")
        return
    print(f"\nConexiones desde {ciudad.title()}:")
    hay = False
    for conexion in conexiones:
        hay = True
        print(f"  -> {conexion['destino']} | {conexion['distancia']:.1f} km | RD$ {conexion['costo']:.2f}")
    if not hay:
        print("Esta ciudad todavía no tiene conexiones.")


def buscar_ciudad(grafo):
    nombre = input("Nombre de la ciudad que desea buscar: ")
    resultado = busqueda_secuencial(grafo.ciudades, nombre.strip().title(), clave=lambda x: x)
    if resultado:
        print(f"Ciudad encontrada: {resultado}")
    else:
        print("Ciudad no encontrada.")


def mostrar_recorrido(grafo, metodo):
    inicio = input("Ciudad inicial: ")
    recorrido = grafo.bfs(inicio) if metodo == "BFS" else grafo.dfs(inicio)
    if recorrido is None:
        print("La ciudad indicada no existe.")
        return
    print(f"Recorrido {metodo}: ", end="")
    primero = True
    for ciudad in recorrido.recorrer():
        if not primero:
            print(" -> ", end="")
        print(ciudad, end="")
        primero = False
    print()


def calcular_ruta(grafo):
    origen = input("Ciudad de origen: ")
    destino = input("Ciudad de destino: ")
    resultado = grafo.ruta_mas_corta(origen, destino)
    if resultado is None:
        print("No existe una ruta entre esas ciudades o alguna no está registrada.")
        return
    print("\nRuta de menor distancia:")
    primero = True
    for ciudad in resultado["camino"].recorrer():
        if not primero:
            print(" -> ", end="")
        print(ciudad, end="")
        primero = False
    print(f"\nDistancia total: {resultado['distancia']:.1f} km")


def registrar_solicitud(cola, historial):
    detalle = input("Descripción de la solicitud: ").strip()
    if detalle:
        cola.encolar(detalle)
        historial.apilar(f"Solicitud registrada: {detalle}")
        print("Solicitud agregada al final de la cola.")
    else:
        print("La descripción no puede estar vacía.")


def atender_solicitud(cola, historial):
    solicitud = cola.desencolar()
    if solicitud is None:
        print("No hay solicitudes pendientes.")
    else:
        print(f"Solicitud atendida: {solicitud}")
        historial.apilar(f"Se atendió: {solicitud}")


def mostrar_rutas_ordenadas(grafo):
    rutas = grafo.listar_rutas_unicas()
    if rutas.esta_vacia():
        print("No hay conexiones registradas.")
        return
    ordenadas = ordenar_rutas_por_distancia(rutas)
    print("\\n--- CONEXIONES ORDENADAS POR DISTANCIA (MERGE SORT) ---")
    for ruta in ordenadas.recorrer():
        print(f"{ruta['origen']} - {ruta['destino']} | "
              f"{ruta['distancia']:.1f} km | RD$ {ruta['costo']:.2f}")


def mostrar_historial(historial):
    print("\n--- HISTORIAL (más reciente primero) ---")
    if historial.esta_vacia():
        print("No hay operaciones registradas.")
        return
    for evento in historial.recorrer():
        print(f"- {evento}")


def mostrar_solicitudes(cola):
    print("\n--- SOLICITUDES PENDIENTES (FIFO) ---")
    if cola.esta_vacia():
        print("No hay solicitudes pendientes.")
        return
    for solicitud in cola.recorrer():
        print(f"- {solicitud}")


def mostrar_menu():
    print("""
========== RED NACIONAL DE TRANSPORTE ==========
1. Mostrar ciudades
2. Registrar ciudad
3. Registrar conexión entre ciudades
4. Consultar conexiones de una ciudad
5. Buscar ciudad
6. Recorrido BFS
7. Recorrido DFS
8. Calcular ruta de menor distancia (Dijkstra)
9. Registrar solicitud de transporte
10. Atender siguiente solicitud
11. Mostrar solicitudes pendientes
12. Mostrar historial de operaciones
0. Salir
================================================
""")


def main():
    grafo = GrafoTransporte()
    historial = Pila()
    solicitudes = Cola()
    cargar_datos_demo(grafo, historial, solicitudes)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            mostrar_ciudades(grafo)
        elif opcion == "2":
            registrar_ciudad(grafo, historial)
        elif opcion == "3":
            registrar_conexion(grafo, historial)
        elif opcion == "4":
            consultar_conexiones(grafo)
        elif opcion == "5":
            buscar_ciudad(grafo)
        elif opcion == "6":
            mostrar_recorrido(grafo, "BFS")
        elif opcion == "7":
            mostrar_recorrido(grafo, "DFS")
        elif opcion == "8":
            calcular_ruta(grafo)
        elif opcion == "9":
            registrar_solicitud(solicitudes, historial)
        elif opcion == "10":
            atender_solicitud(solicitudes, historial)
        elif opcion == "11":
            mostrar_solicitudes(solicitudes)
        elif opcion == "12":
            mostrar_historial(historial)
        elif opcion == "0":
            print("Gracias por utilizar el sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
