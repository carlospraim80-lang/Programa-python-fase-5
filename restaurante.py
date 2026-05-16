# Programa-python-fase-5
# Estudiante:Carlos Germán Merchán Álvarez
# Grupo:376
# Programa:Ingenieria de sistemas 
# Codigo fuente:Autoria propia
# Problema 2: Se gestionan los precios de un menu de restaurante
# ------
# Matriz de productos
# Estructura: [Nombre, Categoria, Precio Base]
menu = [["Cocido Boyacense", "Plato Fuerte", 24000],
        ["Arepa de Maiz Dulce", "Entrada", 3000],
        ["Masato", "Bebidas", 2000],
        ["Café Espresso", "Bebidas", 7000],
        ["Tarta tres leches", "Postre", 30000],
        ["Sancocho", "Sopa", 13000]]
# -----
# Parámetros de la promoción
Categoria_Objetivo = "Bebidas"
Umbral_Precio = 5000
Descuento = 0.15 # 15%
 # -----
 # Modulo (función) para calcular precio final
def calcular_precio_final(producto): 
    
 nombre, categoria, precio_base = producto

# Verificación de condiciones
 if categoria == Categoria_Objetivo and precio_base > Umbral_Precio:
        precio_final = precio_base * (1- Descuento)
 else:
        precio_final = precio_base 
    
 return precio_final

# Ejecutar y mostrar resultados
print("=== Menú del restaurante - promociones ===\n")
for item in menu:
    nombre, categoria, precio_base = item 
    precio_final = calcular_precio_final(item)

# Mostrar cada producto con precio base y el precio final con la promoción aplicada
    print(f"producto: {nombre}")
    print(f"categoria: {categoria}")
    print(f"precio base: $ {precio_base:.2f}\n") 
    print(f"precio final: ${precio_final:.2f}\n")    