# Red Nacional de Transporte

Aplicación de consola desarrollada en Python para representar una red de ciudades conectadas mediante rutas de transporte.

## Requisitos
- Python 3.10 o superior.
- Visual Studio Code (opcional).
- No requiere bibliotecas externas.

## Cómo ejecutar
1. Descomprima la carpeta.
2. Abra la carpeta `Red_Nacional_Transporte` en Visual Studio Code.
3. Abra la terminal: **Terminal > New Terminal**.
4. Ejecute:

```bash
python main.py
```

En Windows también puede utilizar:

```powershell
py main.py
```

## Funcionalidades
- Registrar y consultar ciudades.
- Registrar conexiones bidireccionales con distancia y costo.
- Buscar ciudades mediante búsqueda secuencial.
- Recorrer la red con BFS y DFS.
- Calcular una ruta de menor distancia mediante Dijkstra.\n- Ordenar conexiones por distancia mediante Merge Sort.
- Registrar solicitudes en una cola FIFO.
- Atender solicitudes en orden de llegada.
- Mantener un historial de operaciones mediante una pila LIFO.

## Estructuras implementadas manualmente
- `ListaEnlazada`: nodos enlazados para ciudades y conexiones.
- `Pila`: historial de operaciones, principio LIFO.
- `Cola`: solicitudes de transporte, principio FIFO.
- `GrafoTransporte`: grafo no dirigido ponderado con listas de adyacencia enlazadas.

Los diccionarios se utilizan como tablas auxiliares de acceso por clave para administrar el grafo y los estados de los algoritmos; no sustituyen las listas enlazadas, pilas o colas evaluadas.

## Algoritmos y complejidad
- Búsqueda secuencial: O(n).
- BFS: O(V + E), con listas de adyacencia.
- DFS: O(V + E), con listas de adyacencia.
- Dijkstra: O(V² + E), usando selección manual del vértice no procesado de menor distancia.
- Merge Sort: O(n log n), disponible en `algoritmos.py` para ordenar una lista enlazada de registros de rutas por distancia.

## Datos de demostración
El sistema inicia con ciudades y conexiones de ejemplo de República Dominicana. Los datos se mantienen en memoria durante la ejecución; al cerrar el programa se reinician.

## Organización
- `main.py`: menú y flujo principal.
- `estructuras.py`: lista enlazada, pila y cola.
- `grafo.py`: grafo, BFS, DFS y Dijkstra.
- `algoritmos.py`: búsqueda secuencial y Merge Sort.
