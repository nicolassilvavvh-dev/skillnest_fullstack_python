#Condicionales

# IF - ELSE

num = int(input("Ingrese un numero: "))
if num > 20:
    print(f"Número {num} es mayor a 20")
else:
    print(f"Número {num} es menor a 20")
# '''
# La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
# Es decir que vamos a imprimir "Número menor a 20"

# CONDICION IF - ELIF - ELSE
#Calificaciones
#Ingresar una calificacion y comprobar si es:
#sobresaliente > 6
#aprobado > 4
#reprobado < 4
cal = float(input("Ingrese calificacion: "))
if num <= 7 and cal >= 6:
    print("sobresaliente")
elif num <= 6.0 and cal >= 4.0:
    print("aprobado")
elif cal <= 4 and cal >= 1:
    print("reprobado")
else:
    print("porfavor ingrese una calificacion")
# '''
# A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
# Es por eso que solo imprimirá: "Número mayor a 50"
# '''
# if num < 60:
#    print("Número menor a 50")

# #No se cumple con la condicional, por lo que no se ejecuta el bloque de código
# 🔢 Operadores lógicos y comparación
# Te presentamos una tabla con los operadores lógicos que puedes utilizar en tus desarrollos de Python.

# Operador	Descripción	Ejemplo
# ==	igual	7 == 7 es verdadero (True)
# 7 == 8 es falso (False)
# !=	distinto	7 != 7 es False
# 7 != 8 es True
# >	mayor que	7 > 8 es False
# 8 > 7 es True
# >=	mayor o igual que	7 >= 8 es False
# 7 >= 7 es True
# <	menor que	7 < 8 es True
# 8 < 7 es False
# <=	menor o igual que	7 <= 7 es True
# 8 <= 7 es False
# and	dos o más expresiones verdaderas	(7 < 8) and (10 < 11) es True
# (7 < 8) and (10 > 11) es False
# (7 > 8) and (10 > 11) es False
# or	al menos una expresión verdadera	(7 < 8) or (10 < 11) es True
# (7 < 8) or (10 > 11) es True
# (7 > 8) or (10 > 11) es False
# not	invierte el valor	not True es False
# not False es True
# not 7 > 8 es True
# not 7 < 8 es False
