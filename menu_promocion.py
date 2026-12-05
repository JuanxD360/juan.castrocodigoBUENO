"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 2: Promoción en menú de restaurante usando matriz y funciones.
"""


def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float = 0.15,
) -> tuple[float, bool]:
    """
    Calcula el precio final de un producto aplicando un descuento si cumple
    con la categoría objetivo y supera el umbral de precio base.

    Retorna una tupla: (precio_final, aplica_descuento)
    """
    cumple_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    cumple_umbral = precio_base > umbral_precio

    if cumple_categoria and cumple_umbral:
        precio_final = precio_base * (1 - porcentaje_descuento)
        aplica_descuento = True
    else:
        precio_final = precio_base
        aplica_descuento = False

    return round(precio_final, 2), aplica_descuento


def procesar_menu(
    menu: list[list],
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float = 0.15,
) -> list[dict]:
    """
    Recorre la matriz del menú [Nombre del producto, Categoría, Precio base]
    y calcula el precio final de cada producto.
    """
    resultados = []

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = float(producto[2])

        precio_final, aplica_descuento = calcular_precio_final(
            precio_base=precio_base,
            categoria=categoria,
            categoria_objetivo=categoria_objetivo,
            umbral_precio=umbral_precio,
            porcentaje_descuento=porcentaje_descuento,
        )

        resultados.append(
            {
                "nombre": nombre,
                "categoria": categoria,
                "precio_base": precio_base,
                "precio_final": precio_final,
                "aplica_descuento": aplica_descuento,
            }
        )

    return resultados


def mostrar_reporte(
    resultados: list[dict],
    categoria_objetivo: str,
    umbral_precio: float,
    porcentaje_descuento: float = 0.15,
) -> None:
    """Muestra en pantalla el detalle de cada producto y su precio final."""
    descuento_pct = int(porcentaje_descuento * 100)
    print("=" * 72)
    print("REPORTE DE PROMOCIÓN DEL MENÚ - RESTAURANTE")
    print(f"Categoría objetivo: {categoria_objetivo} | Umbral: ${umbral_precio:,.2f}")
    print(f"Descuento aplicado (si cumple ambas condiciones): {descuento_pct}%")
    print("=" * 72)

    total_con_promo = 0

    for item in resultados:
        estado = f"PROMO -{descuento_pct}%" if item["aplica_descuento"] else "SIN PROMO"
        if item["aplica_descuento"]:
            total_con_promo += 1

        print(
            f"Producto: {item['nombre']:<24} | "
            f"Categoría: {item['categoria']:<15} | "
            f"Base: ${item['precio_base']:>9,.2f} | "
            f"Final: ${item['precio_final']:>9,.2f} | "
            f"{estado}"
        )

    print("-" * 72)
    print(f"Total de productos evaluados: {len(resultados)}")
    print(f"Total de productos con promoción aplicada: {total_con_promo}")
    print("=" * 72)


def main() -> None:
    # Matriz con al menos 6 productos: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Lomo al trapo", "Platos Fuertes", 42000],
        ["Pollo a la plancha", "Platos Fuertes", 22000],
        ["Filete de salmón", "Platos Fuertes", 38000],
        ["Ensalada César", "Entradas", 18000],
        ["Jugo natural de mango", "Bebidas", 9500],
        ["Tiramisú casero", "Postres", 15000],
        ["Pizza artesanal", "Platos Fuertes", 28500],
    ]

    # Parámetros de la promoción (puedes ajustarlos o pedirlos por consola si deseas)
    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000.0
    porcentaje_descuento = 0.15

    resultados = procesar_menu(
        menu=menu_restaurante,
        categoria_objetivo=categoria_objetivo,
        umbral_precio=umbral_precio,
        porcentaje_descuento=porcentaje_descuento,
    )

    mostrar_reporte(
        resultados=resultados,
        categoria_objetivo=categoria_objetivo,
        umbral_precio=umbral_precio,
        porcentaje_descuento=porcentaje_descuento,
    )


if __name__ == "__main__":
    main()