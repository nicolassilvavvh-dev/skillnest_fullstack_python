# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). 
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, 
# aplica un 15% de descuento. Muestra el subtotal, el descuento aplicado y el total final.

precio = float(input("Ingresa el precio del producto: $"))
cantidad = int(input("Ingresa la cantidad comprada: "))

subtotal = precio * cantidad

if subtotal > 100:
    descuento = subtotal * 0.15
else:
    descuento = 0

total_final = subtotal - descuento

print(f"Subtotal: ${subtotal:.2f}")
print(f"Descuento aplicado: ${descuento:.2f}")
print(f"Total final: ${total_final:.2f}")

# 4. Clasificador de Números
# Pide un número al usuario e indica si es: 
# Positivo-Par, Positivo-Impar, Negativo-Par, Negativo-Impar o Cero.
numero = int(input("Ingresa un número entero: "))

if numero == 0:
    print("El número es Cero.")
elif numero > 0:
    if numero % 2 == 0:
        print("El número es Positivo-Par.")
    else:
        print("El número es Positivo-Impar.")
else:
    if numero % 2 == 0:
        print("El número es Negativo-Par.")
    else:
        print("El número es Negativo-Impar.")
