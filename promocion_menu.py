DESCUENTO = 0.15
FACTOR_DESCUENTO = 1 - DESCUENTO  # 0.85


def menu_por_defecto() -> list[list]:
    """Matriz base de 6 productos en distintas categorías."""
    return [
        ["Bandeja Paisa", "Platos Fuertes", 32000.0],
        ["Sopa del Día", "Entradas", 14000.0],
        ["Lomo al Trapo", "Platos Fuertes", 40000.0],
        ["Arroz con Pollo", "Platos Fuertes", 25000.0],
        ["Limonada Natural", "Bebidas", 8000.0],
        ["Tiramisú", "Postres", 16000.0],
    ]


def ingresar_menu_interactivo() -> list[list]:
    """
    R1: Permite ingresar productos con formato [Nombre, Categoría, Precio base].
    Garantiza al menos 6 productos.
    """
    usar_defecto = input("¿Deseas usar el menú de ejemplo de 6 productos? (s/n): ").strip().lower()
    if usar_defecto in ("s", "si", "sí", ""):
        return menu_por_defecto()

    menu: list[list] = []
    while True:
        while True:
            cantidad_str = input("¿Cuántos productos deseas ingresar? (mínimo 6): ").strip()
            if cantidad_str.isdigit() and int(cantidad_str) >= 6:
                cantidad = int(cantidad_str)
                break
            print("Ingresa un número entero mayor o igual a 6.")

        menu.clear()
        for i in range(1, cantidad + 1):
            print(f"\n--- Producto {i} ---")
            nombre = input("Nombre del producto: ").strip()
            while not nombre:
                nombre = input("El nombre no puede estar vacío. Nombre del producto: ").strip()

            categoria = input("Categoría: ").strip()
            while not categoria:
                categoria = input("La categoría no puede estar vacía. Categoría: ").strip()

            while True:
                try:
                    precio_base = float(input("Precio base: ").strip().replace(",", "."))
                    if precio_base > 0:
                        break
                    print("El precio base debe ser mayor que 0.")
                except ValueError:
                    print("Ingresa un valor numérico válido para el precio base.")

            menu.append([nombre, categoria, precio_base])

        categorias_unicas = {item[1].strip().lower() for item in menu}
        if len(categorias_unicas) >= 2:
            return menu
        print("\nAviso: se recomienda incluir productos de al menos 2 categorías distintas. Intenta de nuevo.")


def ingresar_parametros_promocion() -> tuple[str, float]:
    """R2: Solicita categoría objetivo y umbral de precio base."""
    categoria_objetivo = input("\nCategoría objetivo para el 15% de descuento (Enter = 'Platos Fuertes'): ").strip()
    if not categoria_objetivo:
        categoria_objetivo = "Platos Fuertes"

    while True:
        umbral_str = input("Umbral mínimo de precio base (Enter = 25000): ").strip()
        if not umbral_str:
            umbral_precio = 25000.0
            break
        try:
            umbral_precio = float(umbral_str.replace(",", "."))
            if umbral_precio > 0:
                break
            print("El umbral debe ser mayor que 0.")
        except ValueError:
            print("Ingresa un número válido para el umbral.")

    return categoria_objetivo, umbral_precio


def calcular_precio_final(
    producto: list, categoria_objetivo: str, umbral_precio: float
) -> float:
    """
    R3: Evalúa un producto [Nombre, Categoría, Precio base] y retorna su precio final.
    Aplica 15 % de descuento si pertenece a la categoría objetivo y su precio base
    es estrictamente mayor al umbral; de lo contrario, conserva el precio base.
    """
    _, categoria, precio_base = producto

    cumple_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    cumple_umbral = precio_base > umbral_precio

    if cumple_categoria and cumple_umbral:
        return round(precio_base * FACTOR_DESCUENTO, 2)

    return round(float(precio_base), 2)


def mostrar_reporte(
    menu: list[list], categoria_objetivo: str, umbral_precio: float
) -> None:
    """R4: Muestra nombre del producto, precio base y precio final."""
    print(f"\n=== Reporte de Promoción (15% en '{categoria_objetivo}' con precio base > {umbral_precio}) ===")
    print(f"{'Producto':<24} {'Precio base':>14} {'Precio final':>14} {'Promo':>8}")
    print("-" * 64)

    for producto in menu:
        nombre, _, precio_base = producto
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio)
        aplica_promo = "Sí" if precio_final < round(float(precio_base), 2) else "No"
        print(f"{nombre:<24} {precio_base:>14.2f} {precio_final:>14.2f} {aplica_promo:>8}")


def main() -> None:
    menu = ingresar_menu_interactivo()
    categoria_objetivo, umbral_precio = ingresar_parametros_promocion()
    mostrar_reporte(menu, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()
