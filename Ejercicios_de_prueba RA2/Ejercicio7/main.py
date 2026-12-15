from tienda import Producto, Tienda

def main():
    p1 = Producto("Teclado", 25)
    p2 = Producto("Ratón", 15)
    p3 = Producto("Monitor", 150)

    t = Tienda()

    t.agregar_producto(p1)
    t.agregar_producto(p2)
    t.agregar_producto(p3)

    t.listar_productos()

    print(f"Total: {t.calcular_total()} €")


if __name__ == "__main__":
    main()