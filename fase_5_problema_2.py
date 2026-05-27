menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 30000],
    ["Ensalada", "Saludable", 18000],
    ["Jugo Natural", "Bebida", 12000],
    ["Perro Caliente", "Comida Rapida", 15000],
    ["Pasta", "Italiana", 28000]
]

def calcular_precio_final(categoria, precio):
    
    categoria_objetivo = "Comida Rapida"
    umbral = 20000
    
    # Verificar condiciones
    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio
    
    return precio_final

print("MENU DEL RESTAURANTE")
print("-" * 50)

for producto in menu:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    precio_final = calcular_precio_final(categoria, precio_base)
    
    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base:", precio_base)
    print("Precio final:", precio_final)
    print("-" * 50)