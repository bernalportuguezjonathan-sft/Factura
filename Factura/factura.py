import os
from datetime import datetime

iva = 0.19

# ---------------- archivos ----------------
def crear_archivos():
    if not os.path.exists("inventario.txt"):
        with open("inventario.txt", "w", encoding="utf-8") as f:
            f.write("1|Camiseta|30000|50\n")
            f.write("2|Pantalon|80000|30\n")
            f.write("3|Zapatos|150000|20\n")
    if not os.path.exists("facturas.txt"):
        with open("facturas.txt", "w", encoding="utf-8") as f:
            pass

# ---------------- inventario ----------------
def leer_inventario():
    productos = []
    with open("inventario.txt", "r", encoding="utf-8") as f:
        for linea in f:
            if "|" in linea:
                partes = linea.strip().split("|")
                productos.append({
                    "id": int(partes[0]),
                    "nombre": partes[1],
                    "precio": float(partes[2]),
                    "stock": int(partes[3])
                })
    return productos

def guardar_inventario(lista):
    with open("inventario.txt", "w", encoding="utf-8") as f:
        for p in lista:
            f.write(f"{p['id']}|{p['nombre']}|{p['precio']}|{p['stock']}\n")

def mostrar_inventario():
    prods = leer_inventario()
    print("\n--- INVENTARIO ---")
    for p in prods:
        print(p["id"], p["nombre"], p["precio"], "stock:", p["stock"])

def agregar_producto():
    prods = leer_inventario()
    nuevo_id = max([p["id"] for p in prods]) + 1 if prods else 1
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    prods.append({"id":nuevo_id,"nombre":nombre,"precio":precio,"stock":stock})
    guardar_inventario(prods)
    print("Producto agregado.")

def borrar_producto():
    prods = leer_inventario()
    pid = int(input("ID a borrar: "))
    prods = [p for p in prods if p["id"] != pid]
    guardar_inventario(prods)
    print("Borrado.")

# ---------------- facturas ----------------
def leer_facturas():
    if not os.path.exists("facturas.txt"):
        return []
    with open("facturas.txt","r",encoding="utf-8") as f:
        data = f.read().strip()
        return eval(data) if data else []

def guardar_facturas(lista):
    with open("facturas.txt","w",encoding="utf-8") as f:
        f.write(str(lista))

def crear_factura():
    prods = leer_inventario()
    facturas = leer_facturas()
    cliente = input("Cliente: ")
    items = []
    while True:
        pid = input("ID producto (ENTER fin): ")
        if pid == "": break
        pid = int(pid)
        prod = next((p for p in prods if p["id"]==pid), None)
        if not prod:
            print("No existe.")
            continue
        cant = int(input("Cantidad: "))
        if cant > prod["stock"]:
            print("No hay suficiente stock.")
            continue
        prod["stock"] -= cant
        items.append({"id":prod["id"],"nombre":prod["nombre"],"cant":cant,"precio":prod["precio"]})
    if not items:
        print("Factura cancelada.")
        return
    nuevo_id = max([f["id"] for f in facturas], default=1000) + 1
    factura = {"id":nuevo_id,"fecha":datetime.now().strftime("%Y-%m-%d %H:%M"),"cliente":cliente,"items":items}
    facturas.append(factura)
    guardar_facturas(facturas)
    guardar_inventario(prods)
    print("Factura creada con ID",nuevo_id)

def mostrar_facturas():
    facturas = leer_facturas()
    for f in facturas:
        sub = sum(it["cant"]*it["precio"] for it in f["items"])
        iv = sub*iva
        total = sub+iv
        print(f"\nFactura {f['id']} - {f['cliente']} - {f['fecha']}")
        for it in f["items"]:
            print(f" {it['cant']} x {it['nombre']} = {it['cant']*it['precio']}")
        print("Subtotal:",sub,"IVA:",iv,"TOTAL:",total)

# ---------------- menus ----------------
def menu_inventario():
    while True:
        print("\n1) Ver inventario\n2) Agregar\n3) Borrar\n0) Volver")
        op = input("Opcion: ")
        if op=="1": mostrar_inventario()
        elif op=="2": agregar_producto()
        elif op=="3": borrar_producto()
        elif op=="0": break

def menu_facturas():
    while True:
        print("\n1) Crear factura\n2) Ver facturas\n0) Volver")
        op = input("Opcion: ")
        if op=="1": crear_factura()
        elif op=="2": mostrar_facturas()
        elif op=="0": break

def main():
    crear_archivos()
    while True:
        print("\n==== MENU PRINCIPAL ====\n1) Inventario\n2) Facturas\n0) Salir")
        op = input("Opcion: ")
        if op=="1": menu_inventario()
        elif op=="2": menu_facturas()
        elif op=="0": break

main()
