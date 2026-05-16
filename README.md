# Programa-python-fase-5
# Estudiante:Carlos Germán Merchán Álvarez
# Grupo:376
# Programa:Ingenieria de sistemas 
# Codigo fuente:Autoria propia
# Problema 2: Se gestionan los precios de un menu de restaurante
# ------
# Matriz de productos
# Estructura: [Nombre, Categoria, precio base]
menu = [["Cocido Boyacense", "Plato Fuerte", 24.000],["Arepa de Maiz Dulce", "Entrada", 3.000],["Masato", "Bebidas", 2.000],["Café Espresso", "Bebidas", 7.000],["Tarta tres leches", "Postre", 30.000],["Sancocho", "Sopa", 13.000]]
# -----
# Parámetros de la promoción
Categoria_Objetivo = "Bebidas"
Umbral_Precio = 5.000
Descuento = 0.15 # 15%
 # -----
 # Modulo (función) para calcular precio final
def calcular-precio_final(producto):

    nombre,categoria,precio_base = producto

   # Verificación de condiciones
   if categoria == categoria_objetivo and precio_base > umbral_precio:
    precio_final = precio_base * (1 - descuento)
   else:
    precio_final = precio_base

      return precio_final
# ------
# Ejecutar y mostrar resultados
print("=== Menú del restaurante - promociones ===\n")
 for item in menu:
  nombre, categoria, precio_base = item 
  precio_ final = calcular_precio_final(item)

# Mostrar cada producto con precio base y el precio final con la promoción aplicada
print(f"producto: {nombre}")
print(f"categoria: {categoria}")
print(f"precio base: $ {precio_base:.2f}\n")     