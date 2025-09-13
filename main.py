import random

caracteres = caracteres = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
longitud = int(input("Digita la longitud de la contrasena"))
contrasena = ""

for i in range(longitud):
    contrasena += random.choice(caracteres)

print(contrasena)