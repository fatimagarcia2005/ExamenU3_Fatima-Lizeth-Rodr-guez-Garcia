import random
n = int(input("Cuantos puntos quieres generar: "))
d = 0
for i in range(n):
    x = random.random()
    y = random.random()
    if x*x + y*y <= 1:
        d = d + 1
pi = 4 * d / n
print("\nPuntos dentro del circulo:", d)
print("Total de puntos:", n)
print("Aproximacion de PI:", pi)
