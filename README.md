# Programa-python-fase-5
# Estudiante:Carlos Germán Merchán Álvarez
# Grupo:376
# Programa:Ingenieria de sistemas 
# Codigo fuente:Autoria propia
# Problema 2: Se gestionan los precios de un menu de restaurante
# ------
# Matriz de productos
# Estructura: [Nombre, Categoria, Precio Base]
menu = [["Cocido Boyacense", "Plato Fuerte", 24.000],["Arepa de Maiz Dulce", "Entrada", 3.000],["Masato", "Bebidas", 2.000],["Café Espresso", "Bebidas" 7.000],["Tarta tres leches", "Postre", 30.000],["Sancocho", "Sopa", 13.000]]
# -----
# Parámetros de la promoción
Categoria_Objetivo = "Bebidas"
Umbral_Precio = 5.000
Descuento = 0.20 # 20%
 # -----
 # Modulo (función) para calcular precio final
 def calcular_precio_final(producto): Nombre, categiria, precio_base = producto

# Verificación de condiciones
if categoria == categoria_objetivo and precio_base > umbral_precio:
precio_final = precio_base * (1- descuento)
else:
    Precio_final = precio_base

    return precio_final
# ------
# Ejecutar y mostrar resultados
print("=== Menú del restaurante - promociones ===\n")
 for item in menu: nombre, categiria, precio_base = item precio_ final = calcular_precio_final(item)
    