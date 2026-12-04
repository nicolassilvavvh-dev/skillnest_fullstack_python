# Mensaje inicial
nombre = "Alex"
print("Hola", nombre)

if 8 > 3:
    pass


# nu = int(input("Ingresar edad: "))
# if nu == 18:
#     print("Tienes 18")
# else:
#     print("incorrecto")

    import random
n = random.randint(5, 10)
dia = random.choice(["lunes", "viernes"])
print(n)
print(dia)

for n in range(1, 4):
    print(n)




print(int(7.9), float(3), type("5"))

nombre = "Sol" 
edad = 16




print(f"Hola {nombre} {edad}"); 
print("Hola {} {}".format(nombre, edad)); 
print("Hola %s %d" % (nombre, edad))

texto = "PYTHON web"
print(texto.lower().replace("web", "3").upper())

palabra = "banana"
print(palabra.count("a"), palabra.find("na"), palabra[0])

print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())

datos = [4, 8, 12]
datos[1] = 10
datos.append(20)
datos.pop(0)
print(datos)

matriz = [[2, 4, 6], [7, 8, 9]]
print(matriz[1][2])

a = [1, 2] * 2 + [3]
print(a[1:4])

t = (2, 4)
t = t + (6,)

print(t)

p = {"nombre": "Sol", "edad": 16}
print("edad" in p, p.get("curso", "Sin curso"), len(p))

a = {"x": 1}
b = a.copy()
b.update({"x": 2})
a.clear()
print(len(a), b["x"])

edad = 18 
inscrito = False
if edad < 18 and inscrito:
    print("Nose")
elif edad > 18 or inscrito:
    print("NOse")
elif edad != 18:    
    print("NOSe")
elif edad >= 18 and not inscrito:
    print("NOSE")
else:
    print("NOSE2")

# a = float(input("Primera nota: "))
# b = float(input("Segunda nota: "))
# promedio = (a + b) / 2
# if promedio >= 6:
#     print("Sobresaliente")
# elif promedio >= 4:
#     print(f"Aprobado: {promedio}")
# else:
#     print("Reprobado")

archivo = "Informe FINAL.PY".lower()
partes = archivo.split(" ")
nombre = "_".join(partes)
if nombre.endswith(".py"):
    print(nombre)
else:
    print("Inválido")

nombres = ["Ana", "Luis", "Eva"]
nombres.reverse()
if nombres.index("Ana") == 2:
    print(nombres[0])
else:
    print("Ana")

    t = (9, 3, 6)
a = [9, 3, 6]
b = sorted(a)
a.sort(reverse=True)
if sum(t) == 18 and max(t) - min(t) == 6:
    print(b[0], a[0], t[:2])
else:
    print("Error")

    codigo = "AB12"
if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
    print("Válido")
elif codigo.isdigit() or codigo.islower():
    print("Revisar")
else:
    print("Inválido")

usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
u = usuarios["u1"]
if u["edad"] >= 18 and "Python" in u["cursos"]:
    print(u["cursos"][1])
else:
    print("Sin acceso")

stock = {"a": 2, "b": 4, "c": 1}
x = stock.pop("b")
del stock["c"]
if "b" not in stock and x == 4:
    print(len(stock))
else:
    print(0)

n = 25
if n > 10:
    print("A")
if n > 20:
    print("B")
elif n > 5:
    print("C")
else:
    print("D")

edad = 18
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")

codigo = "PY2026"
if codigo == "PY2026":
    print("Correcto")
else:
    print("Incorrecto")

# nota = float(input("Nota: "))
# if nota >= 4.0:
#     print("Aprobado")
# else:
#     print("Reprobado")

niveles = ("básico", "medio")
niveles = (niveles[0],"avanzado")
if niveles[1] == "avanzado":
    print(niveles)

cantidad = 3
if cantidad > 0:
    print("Productos: ", + cantidad)
else:
    print("Sin productos")


# a = float(input("Nota 1: "))
# b = float(input("Nota 2: "))

# notas = []
# notas.append(a)
# notas.append(b)

# prom = (notas[0] + notas[1]) / len(notas)

# if prom >= 4:
#     print("Aprobado")
# else:
#     print("Reprobado")

# Desafio 1
tienda = {"productos": ["pan", "leche", "arroz"]}
p = input("Producto: ").lower()
productos = tienda["productos"]
if p in productos:
    pos = productos.index(p)
    print(f"Posición: {pos}")
else:
    print("No disponible")

stock = {"pan": 5, "leche": 3}
p = input("Producto: ").lower()
c = input("Cantidad a agregar: ")
if p in stock and c.isdigit():
    cantidad = int(c)
    actual = stock.get(p)
    stock.update({p: actual + cantidad})
    print(stock[p])
else:
    print("Dato inválido")

archivo = input("Archivo: ").lower()
if archivo.endswith(".py") and len(archivo) > 3:
    print("Archivo Python")
else:
    print("Archivo inválido")

# Desafio 1
nombre = input("Nombre: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

notas = [n1, n2, n3]

if (1.0 <= notas[0] <= 7.0) and (1.0 <= notas[1] <= 7.0) and (1.0 <= notas[2] <= 7.0):
    promedio = sum(notas) / len(notas)
    mayor = max(notas)
    menor = min(notas)
    
    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"
        
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Mayor: {mayor}")
    print(f"Menor: {menor}")
    print(f"Clasificación: {clasificacion}")
else:
    print("Datos no válidos")


# Desafio 2
catalogo = {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000}

cliente = input("Nombre del cliente: ")
producto = input("Producto: ")
cantidad = int(input("Cantidad: "))

cliente = cliente.strip()
producto = producto.lower()

if producto not in catalogo:
    print("Error: el producto no existe en el catálogo.")
elif cantidad <= 0:
    print("Error: la cantidad debe ser mayor que 0.")
else:
    precio = catalogo[producto]
    subtotal = precio * cantidad

    if subtotal >= 30000:
        descuento = subtotal * 0.15
    elif subtotal >= 15000:
        descuento = subtotal * 0.10
    else:
        descuento = 0

    descuento = int(descuento)
    total = subtotal - descuento

    print("Cliente:", cliente)
    print("Producto:", producto)
    print("Cantidad:", cantidad)
    print("Subtotal: $", subtotal)
    print("Descuento: $", descuento)
    print("Total: $", total)

# Desafio 3 
nombre = input("Nombre ficticio: ")
edad = int(input("Edad: "))
categoria = input("Categoría: ").lower()
inscripcion = input("Inscripción (si/no): ").lower()
codigo = input("Código: ")

categorias_permitidas = ("estudiante", "expositor")
persona = {
    "nombre": nombre,
    "edad": edad,
    "categoria": categoria,
    "inscripcion": inscripcion,
    "codigo": codigo
}

if persona["edad"] < 15 or persona["edad"] > 99:
    print("Problema: edad fuera de rango (debe ser entre 15 y 99).")
elif persona["categoria"] not in categorias_permitidas:
    print("Problema: categoría no permitida.")
elif persona["inscripcion"] != "si":
    print("Problema: inscripción no válida.")
elif (
    len(persona["codigo"]) != 6
    or not persona["codigo"].isalnum()
    or persona["codigo"][:2] != "LV"
):
    print("Problema: código inválido.")
else:
    print("Acceso autorizado:", persona["nombre"])