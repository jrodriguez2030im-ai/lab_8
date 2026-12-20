"""EJERCICIO 02 Modulos e integracion

Organiza la aplicacion en tres modulos de esta carpeta:
- datos.py: contiene PRODUCTOS (ya entregado).
- operaciones.py: implementa generar_reporte siguiendo su enunciado.
- main.py: importa los datos y la funcion, y muestra los resultados con print.
No copies los datos ni la funcion dentro de este archivo.
No importes archivos de otros ejercicios.

Con PRODUCTOS, el reporte esperado es:
{"disponibles": ["cafe", "torta", "pan"],
 "valor_total": 180,
 "hay_agotados": True,
 "categorias": {"bebida", "postre", "comida"},
 "precios_con_recargo": [("cafe", 11.0), ("torta", 27.5), ("pan", 5.5)]}
El orden de los elementos del set puede cambiar.

Con [] se espera:
{"disponibles": [], "valor_total": 0, "hay_agotados": False,
 "categorias": set(), "precios_con_recargo": []}

Ejecuta desde la raiz: python ejercicio_2/main.py
agrega otro ejemplo con print y su resultado esperado en un comentario.
Haz un commit: "Resuelve ejercicio 2".
"""

# TODO: importa PRODUCTOS desde datos.
from datos import PRODUCTOS
# TODO: importa generar_reporte desde operaciones.
from operaciones import generar_reporte

# TODO: una vez completadas las importaciones, descomenta estas lineas.

print(generar_reporte(PRODUCTOS))


print(generar_reporte([]))

# TODO: agrega otro ejemplo con print y su resultado esperado en un comentario.





from datos import PRODUCTOS
from operaciones import generar_reporte

print(generar_reporte(PRODUCTOS))
# Esperado:
# {"disponibles": ["cafe", "torta", "pan"],
#  "valor_total": 180,
#  "hay_agotados": True,
#  "categorias": {"bebida", "postre", "comida"},
#  "precios_con_recargo": [("cafe", 11.0), ("torta", 27.5), ("pan", 5.5)]}

print(generar_reporte([]))
# Esperado:
# {"disponibles": [], "valor_total": 0, "hay_agotados": False,
#  "categorias": set(), "precios_con_recargo": []}

# Ejemplo propio
productos_extra = [
    {"nombre": "jugo", "precio": 12, "stock": 4, "categoria": "bebida"},
    {"nombre": "galleta", "precio": 7, "stock": 2, "categoria": "postre"},
]
print(generar_reporte(productos_extra))
# Esperado:
# {"disponibles": ["jugo", "galleta"],
#  "valor_total": 62,
#  "hay_agotados": False,
#  "categorias": {"bebida", "postre"},
#  "precios_con_recargo": [("jugo", 13.2), ("galleta", 7.7)]}