import random
import math

# ----------------------------------------------
# Estimación de PI usando el método Monte Carlo
# ----------------------------------------------

def estimar_pi(num_puntos):
    dentro = 0  # Contador de puntos dentro del círculo

    for _ in range(num_puntos):
        x = random.random()   # Número entre 0 y 1
        y = random.random()

        # Verificamos si el punto cae dentro del cuarto de círculo
        if x*x + y*y <= 1:
            dentro += 1

    # Fórmula de Monte Carlo
    pi_est = 4 * dentro / num_puntos
    return pi_est


# --------- EJECUCIÓN ---------
puntos = 100000  # Puedes aumentar este número para mejor precisión
pi_aprox = estimar_pi(puntos)

print(f"Usando {puntos} puntos, la estimación de π es: {pi_aprox}")
print(f"Error absoluto: {abs(math.pi - pi_aprox)}")