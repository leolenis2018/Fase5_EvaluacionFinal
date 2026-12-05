#Alumno: Leonardo Lenis
#Grupo: 213022A - 2204

# Problema 2: Promoción en el menú de un restaurante usando una matriz
# Formato de cada producto: [Nombre del producto, Categoría, Precio base]


def calcular_precio_final(producto, categoria_objetivo, umbral_precio, porcentaje_descuento=0.15):
    """
    Calcula el precio final de un producto aplicando un descuento del 15 %
    si pertenece a la categoría objetivo y su precio base es mayor al umbral.
    """
    _, categoria, precio_base = producto

    cumple_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    cumple_precio = precio_base > umbral_precio

    if cumple_categoria and cumple_precio:
        precio_final = precio_base * (1 - porcentaje_descuento)
    else:
        precio_final = precio_base

    return precio_final


def mostrar_menu_con_promocion(menu, categoria_objetivo, umbral_precio):
    """Muestra el nombre, precio base y precio final de cada producto en el menú."""
    print("=" * 65)
    print(f"PROMOCIÓN ACTIVA: 15% de descuento en '{categoria_objetivo}' con precio > ${umbral_precio:,.2f}")
    print("=" * 65)
    print(f"{'Producto':<25} {'Precio Base':>15} {'Precio Final':>15}")
    print("-" * 65)

    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio)
        print(f"{nombre:<25} ${precio_base:>14,.2f} ${precio_final:>14,.2f}")

    print("=" * 65)


def main():
    # Matriz con al menos 6 productos de diferentes categorías
    menu = [
        ["Hamburguesa Clásica", "Platos Fuertes", 24000],
        ["Pizza Artesanal", "Platos Fuertes", 38000],
        ["Ensalada César", "Entradas", 18000],
        ["Jugo Natural", "Bebidas", 9000],
        ["Limonada de Coco", "Bebidas", 16000],
        ["Tiramisú", "Postres", 15000],
        ["Sopa del Día", "Entradas", 52000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000

    mostrar_menu_con_promocion(menu, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()