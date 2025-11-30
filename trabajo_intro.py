import random

#funciones de lecturas de archivos

def leer_productos():
    productos = []
    try:
        with open("productos.txt", "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            for linea in lineas:
                datos = linea.strip().split(":")
                productos.append(datos)
    except:
        pass
    return productos

def leer_paises():
    paises = []
    try:
        with open("paises.txt", "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            for linea in lineas:
                datos = linea.strip().split(":")
                paises.append(datos)
    except:
        pass
    return paises

def leer_ventas():
    ventas = []
    try:
        with open("ventas.txt", "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            for linea in lineas:
                datos = linea.strip().split(":")
                ventas.append(datos)
    except:
        pass
    return ventas


#registro inicial de productos

def registrar_productos():
    n = int(input("¿Cuántos productos deseas registrar? (máx 50): "))
    if n > 50:
        n = 50

    for i in range(n):
        print("\nRegistro de producto", i+1)
        idp = input("ID del producto: ")
        nombre = input("Nombre: ")
        precio = float(input("Precio base: "))
        stock = random.randint(100, 500)   # stock automático

        fila = idp + ":" + nombre + ":" + str(precio) + ":" + str(stock)

        with open("productos.txt", "a", encoding="utf-8") as archivo:
            archivo.write(fila + "\n")

#-----------REPORTE DE VENTAS DEL MES--------------#

def reporte_ventas_mes():
    try:
        with open("ventas.txt", "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()

        if len(lineas) == 0:
            print("No hay ventas registradas.")
            return

        total_ventas = 0
        total_recaudado = 0
        productos = []        
        productos_cont = []   
        paises = []           
        paises_cont = []      

        for linea in lineas:
            partes = linea.strip().split(":")

            
            id_producto = partes[2]
            id_pais = partes[3]
            precio_total = float(partes[5])
            total_ventas += 1
            total_recaudado += precio_total

            # Contar productos vendidos
            if id_producto not in productos:
                productos.append(id_producto)
                productos_cont.append(1)
            else:
                pos = productos.index(id_producto)
                productos_cont[pos] += 1

            # Contar país más frecuente
            if id_pais not in paises:
                paises.append(id_pais)
                paises_cont.append(1)
            else:
                pos2 = paises.index(id_pais)
                paises_cont[pos2] += 1

        # Obtener posiciones de máximos
        pos_prod = productos_cont.index(max(productos_cont))
        pos_pais = paises_cont.index(max(paises_cont))

        print("\n===== REPORTE DE VENTAS =====")
        print("Total de ventas realizadas:", total_ventas)
        print("Total recaudado: S/.", total_recaudado)
        print("Producto más vendido (ID):", productos[pos_prod], "-", productos_cont[pos_prod], "ventas")
        print("País con más compras (ID):", paises[pos_pais], "-", paises_cont[pos_pais], "ventas")
        print("========================================\n")

    except FileNotFoundError:
        print("El archivo ventas.txt no existe. Primero realice ventas.")

        
        
#registro inicial de paises

def registrar_paises():
    n = int(input("¿Cuántos países deseas registrar? (máx 15): "))
    if n > 15:
        n = 15

    for i in range(n):
        print("\nRegistro de país", i+1)
        idp = input("ID del país: ")
        nombre = input("Nombre: ")
        tasa = float(input("Tasa de impuesto (ej 0.18): "))

        fila = idp + ":" + nombre + ":" + str(tasa)

        with open("paises.txt", "a", encoding="utf-8") as archivo:
            archivo.write(fila + "\n")


#procesar una venta

def registrar_venta():
    cliente = input("Nombre del cliente: ")
    direccion = input("Dirección: ")

    productos = leer_productos()
    paises = leer_paises()

    id_producto = input("ID del producto a vender: ")
    id_pais = input("ID del país destino: ")
    cantidad = int(input("Cantidad: "))

    # Buscar producto
    producto_encontrado = None
    for p in productos:
        if p[0] == id_producto:
            producto_encontrado = p
            break

    if producto_encontrado is None:
        print("Producto no encontrado.")
        return

    # Buscar país
    pais_encontrado = None
    for x in paises:
        if x[0] == id_pais:
            pais_encontrado = x
            break

    if pais_encontrado is None:
        print("País no encontrado.")
        return

    precio_base = float(producto_encontrado[2])
    stock_actual = int(producto_encontrado[3])
    tasa = float(pais_encontrado[2])

    if cantidad > stock_actual:
        print("No hay stock suficiente.")
        return

    precio_total = (precio_base * cantidad) * (1 + tasa)
    print("Precio total:", precio_total)

    # Guardar venta
    fila = cliente + ":" + direccion + ":" + id_producto + ":" + id_pais + ":" + str(cantidad) + ":" + str(precio_total)
    with open("ventas.txt", "a", encoding="utf-8") as archivo:
        archivo.write(fila + "\n")

    # Actualizar stock
    producto_encontrado[3] = str(stock_actual - cantidad)

    # Reescribir productos
    texto = ""
    for p in productos:
        fila = p[0] + ":" + p[1] + ":" + p[2] + ":" + p[3] + "\n"
        texto = texto + fila

    with open("productos.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto)

    print("Venta registrada con éxito.")


#reportes

def reporte_min_stock():
    productos = leer_productos()
    if len(productos) == 0:
        print("No hay productos.")
        return
    
    min_stock = int(productos[0][3])
    nombres = [productos[0][1]]

    for p in productos[1:]:
        st = int(p[3])
        if st < min_stock:
            min_stock = st
            nombres = [p[1]]
        elif st == min_stock:
            nombres.append(p[1])

    print("Producto(s) con menor stock:", nombres, "- Stock:", min_stock)


def reporte_mayor_impuesto():
    paises = leer_paises()
    if len(paises) == 0:
        print("No hay países.")
        return
    
    max_tasa = float(paises[0][2])
    nombres = [paises[0][1]]

    for p in paises[1:]:
        t = float(p[2])
        if t > max_tasa:
            max_tasa = t
            nombres = [p[1]]
        elif t == max_tasa:
            nombres.append(p[1])

    print("País(es) con mayor impuesto:", nombres, "- Tasa:", max_tasa)


def reporte_ganancia_potencial():
    productos = leer_productos()
    for p in productos:
        nombre = p[1]
        precio = float(p[2])
        stock = int(p[3])
        print(nombre, ": Ganancia potencial =", precio * stock)


#Ordenar productos

def ordenar_por_precio():
    productos = leer_productos()

    # Burbuja
    for i in range(len(productos)):
        for j in range(len(productos) - 1):
            if float(productos[j][2]) < float(productos[j+1][2]):
                productos[j], productos[j+1] = productos[j+1], productos[j]

    print("\nProductos ordenados (Mayor precio → Menor precio):")
    for p in productos:
        print(p)


#Busqueda lineal del precio final de un producto

def buscar_precio_final():
    productos = leer_productos()
    paises = leer_paises()

    idp = input("ID del producto: ")
    idc = input("ID del país: ")

    producto = None
    pais = None

    # Búsqueda lineal
    for x in productos:
        if x[0] == idp:
            producto = x
            break

    for y in paises:
        if y[0] == idc:
            pais = y
            break

    if producto is None or pais is None:
        print("No encontrado.")
        return

    precio = float(producto[2])
    tasa = float(pais[2])
    precio_final = precio * (1 + tasa)

    print("Precio final:", precio_final)


#inventario

def aumentar_stock():
    productos = leer_productos()
    idp = input("ID de producto: ")
    cantidad = int(input("Cantidad a ingresar: "))

    encontrado = False
    for p in productos:
        if p[0] == idp:
            p[3] = str(int(p[3]) + cantidad)
            encontrado = True
            break

    if not encontrado:
        print("Producto no encontrado.")
        return

    texto = ""
    for p in productos:
        texto += p[0] + ":" + p[1] + ":" + p[2] + ":" + p[3] + "\n"

    with open("productos.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto)

    print("Stock actualizado.")


#Stock total de productos

def stock_total_recursivo(lista, n):
    if n == 0:
        return 0
    return int(lista[n-1][3]) + stock_total_recursivo(lista, n-1)


def calcular_stock_total():
    productos = leer_productos()
    n = int(input("¿Cuántos primeros productos deseas sumar?: "))

    if n > len(productos):
        n = len(productos)

    total = stock_total_recursivo(productos, n)
    print("Stock total de los primeros", n, "productos:", total)

#menú principal

def main():
    opcion = ""
    while opcion != "0":
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Registrar productos")
        print("2. Registrar países")
        print("3. Registrar venta")
        print("4. Reportes")
        print("5. Ordenar productos por precio")
        print("6. Buscar precio final (búsqueda lineal)")
        print("7. Aumentar stock")
        print("8. Stock total (recursivo)")
        print("0. Salir")

        opcion = input("Opción: ")
        match opcion:
            case "1":
                registrar_productos()
            case "2":
                registrar_paises()
            case "3":
                registrar_venta()
            case "4":
                # SUBMENÚ DE REPORTES
                sub = ""
                while sub != "0":
                    print("\n===== REPORTES =====")
                    print("1. Producto con menor stock")
                    print("2. País con mayor impuesto")
                    print("3. Ganancia potencial por producto")
                    print("4. Reporte de ventas del mes")
                    print("0. Volver al menú principal")
                    sub = input("Opción: ")
                    match sub:
                        case "1":
                            reporte_min_stock()
                        case "2":
                            reporte_mayor_impuesto()
                        case "3":
                            reporte_ganancia_potencial()
                        case "4":
                            reporte_ventas_mes()
                        case "0":
                            print("Volviendo al menú principal...")
                        case _:
                            print("Opción no válida en reportes.")

            case "5":
                ordenar_por_precio()
            case "6":
                buscar_precio_final()
            case "7":
                aumentar_stock()
            case "8":
                calcular_stock_total()
            case "0":
                print("Saliendo...")
            case _:
                print("Opción no válida.")

main()


