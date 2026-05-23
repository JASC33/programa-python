# Matriz del menú del restaurante
menu = [
    ["Hamburguesa", "Comida Rapida", 18000],
    ["Pizza", "Comida Rapida", 25000],
    ["Ensalada", "Saludable", 15000],
    ["Pasta", "Italiana", 30000],
    ["Jugo Natural", "Bebida", 8000],
    ["Sushi", "Japonesa", 40000]
]

# Categoría objetivo y umbral
categoria_objetivo = "Comida Rapida"
umbral_precio = 20000

# Función para calcular el precio final
def calcular_precio_final(categoria, precio):
    
    # Aplicar descuento del 15%
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio
    
    return precio_final

# Mostrar resultados
print("MENU DEL RESTAURANTE")
print("------------------------------")

for producto in menu:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base:", precio_base)
    print("Precio final:", precio_final)
    print("------------------------------")