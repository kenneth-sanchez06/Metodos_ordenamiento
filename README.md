# Comparación de Métodos de Ordenamiento en Python

Proyecto en Python que implementa cinco algoritmos clásicos de ordenamiento, mide sus tiempos de ejecución en archivos CSV (`N;Tiempo`) para tamaños crecientes de entrada y grafica la comparativa de rendimiento entre cada uno.

## Tecnologías
- Python 3
- `pandas`
- `matplotlib` (`matplotlib.pyplot`)
- Librería estándar de Python (`random`, `copy`, `time`)

## Estructura del proyecto
```text
├── metodos_ordenamiento.py: Implementa metodo_burbuja, metodo_insercion, metodo_seleccion, metodo_mezcla (junto con su función auxiliar mezclar) y metodo_quicksort
├── archivo_tiempo.py: Genera una lista base de 1000 enteros aleatorios entre 0 y 200, evalúa los cinco métodos en incrementos de 100 (100 hasta 1000) usando copias independientes y exporta los tiempos con formato de 5 decimales a burbuja.csv, insercion.csv, seleccion.csv, mezcla.csv y quicksort.csv.
├── grafica.py: Lee dos metodos de ordenamiento separados por ; mediante pandas.read_csv y traza una gráfica comparativa N vs. Tiempo con leyenda y cuadrícula usando matplotlib.   
└── README.md
```

## Ejecución
- Clona o descarga metodos_odenamiento.py, archivo_tiempo.py y grafica.py en un directorio.
- Asegurate de tener instalado pandas y matplotlib
- Ejecuta primero el script de medición para generar los archivos .csv de tiempos.
- Ejecuta el script de visualización para generar la gráfica comparativa.

## Autor
Angel Kenneth Sánchez Sandoval
