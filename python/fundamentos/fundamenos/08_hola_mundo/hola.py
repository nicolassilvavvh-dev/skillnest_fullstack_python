# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print("Hola, mundo")




# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
print("Hola,",nombre)


# b) Usando +
print("Hola, " + nombre)




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
print("Hola,", numero, "!")


# b) Usando +
print("Hola, " + str(numero) + "!")
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
print("me encanta comer {} y {}".format(comida1, comida2))


# b) Con f-string
print(f"me encanta comer {comida1} y {comida2}")



comidafav = "pure"
# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
print(f"""¡ME ENCANTA COMER {comida1.upper()} y {comida2.upper}
Aunque me gusta mas el {comidafav.lower()}.""")

#Desafio extra
# Crear una lista con las letras separadas de la palabra
# " Parangaricutirimicuaro".
# Crear 4 variables con palabras utilizando las letras
# de esta lista. (Utilizando posiciones).
# Uniendolas en una frase final.

#ejemplo "acuario"
listaLetras = ["p","a","r","a","n","g","a","r","i","c","u","t","i","r","i","m","i","c","u","a","r","o"]
palabra1 = listaLetras[2].upper() + listaLetras[8] + listaLetras[21]
print(palabra1)
palabra2 = listaLetras[9].upper() + listaLetras[21] + listaLetras[2] + listaLetras[11] + listaLetras[1] + listaLetras[7]
print(palabra2)
palabra3 = listaLetras[8] + listaLetras[1] + listaLetras[5] + listaLetras[3]
print(palabra3)
palabra4 = listaLetras[1].upper() + listaLetras[10] + listaLetras[2] + listaLetras[3]
print(palabra4)

print(f"voy con {palabra4} a {palabra2} leña al {palabra1} por una buena {palabra3}")