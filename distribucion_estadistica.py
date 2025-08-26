from scipy.stats import binom, poisson, norm, expon
import matplotlib.pyplot as plt


# Bimon => Distribución Binomial

"""
Binomial -> binom
Somos una empresa de fabricación de componentes
Vamos a inspeccionar 100 componentes -> Sabemos que el 5% son defectuosos (p = 0.05)

-> Saber la probabilidad de que encontremos 8 piezas defectuosas (Caso critico -> No puede pasar)
-> Saber la probabilidad de que 5 o menos sean defectuosos (Caso aceptable)
"""

numero_exito_esperado_critico = 8 # Número de éxitos esperados (en este caso, número de componentes defectuosos)
numero_exito_esperado_aceptable = 5 # Número de éxitos esperados (en este caso, número de componentes defectuosos aceptables)
numero_ensayos = 100 # Número de ensayos a evaluar en la formula
probabilidad_exito = 0.05 # Probabilidad de éxito (en este caso, que un componente sea defectuoso)


probabilidad_lote_critico = binom.pmf(
    numero_exito_esperado_critico,
    numero_ensayos,
    probabilidad_exito
    ) # PMF -> Función de masa de probabilidad -> Asigna una probabilidad exacta a cada valor discreto

print(f"La probabilidad de obtener un lote crítico (8 defectuosos) es: {probabilidad_lote_critico * 100:.2f}%")

#CDF -> Función de Distribución Acumulativa -> Asigna una probabilidad acumulada a cada valor discreto

probabilidad_lote_aceptable = binom.cdf(
    numero_exito_esperado_aceptable,
    numero_ensayos,
    probabilidad_exito
    )

print(f"La probabilidad de obtener un lote aceptable (5 o menos defectuosos) es: {probabilidad_lote_aceptable * 100:.2f}%")


'''
Poisson -> poisson
Un call center recibe en promedio 24 llamadas en 2 horas.
-> Saber la probabilidad de recibir 18 llamadas en una hora (Caso crítico -> Saturación del sistema)
-> Saber la probabilidad de recibir entre 10 a 14 llamadas en una hora (Caso aceptable -> Operación normal)
-> Saber la probabilidad de recibir 5 o menos llamadas en una hora (Caso baja demanda -> Cuestionamiento del servicio)
'''

variable_lambda = 24/2 # Recordemos que lambda representa el promedio de ocurrencia de evento en un intervalo de tiempo
numero_exito_poisson_critico = 18 # Número de éxitos esperados (en este caso, número de llamadas)

probabilidad_poisson_critico = poisson.pmf(
    numero_exito_poisson_critico,
    variable_lambda
)

print(f"La probabilidad de recibir un número crítico de llamadas (18) en una hora es: {probabilidad_poisson_critico * 100:.2f}%")

probabilidad_exito_poisson_aceptable = poisson.cdf(14, variable_lambda) - poisson.cdf(9, variable_lambda)
'''
P(9 < X <= 14) = P(X <= 14) - P(X > 9)
'''
print(f"La probabilidad de recibir entre 10 y 14 llamadas en una hora es: {probabilidad_exito_poisson_aceptable * 100:.2f}%")

probabilidad_poisson_critico_baja = poisson.cdf(5, variable_lambda)
print(f"La probabilidad de recibir 5 o menos llamadas en una hora es: {probabilidad_poisson_critico_baja * 100:.2f}%")

'''
Normal -> norm
Una tienda tiene ventas diaras de una media de $500.000 y desviación estandar de $80.000
-> Saber la probabilidad de que las ventas diarias sean menores a $250.000 (Caso crítico -> Pérdida de ganancias)
-> Saber la probabilidad de que las ventas diarias estén entre $400.000 y $600.000 (Caso aceptable -> Operación normal)
-> Saber la probabilidad de que las ventas diarias superen los $900.000 (Superávit -> Oportunidad de crecimiento)
'''

mu = 500000 # Media de las ventas diarias -> Representa el promedio de todos los datos
sigma = 80000 # Desviación estándar de las ventas diarias -> Representa la variabilidad de los datos
ventas_perdida = 250000
ventas_superavit = 900000

ventas_aceptables = (400000, 600000) # Rango de ventas aceptables

probabilidad_normal_perdida = norm.cdf(ventas_perdida, mu, sigma)
print(f"La probabilidad de que las ventas diarias sean menores a $250.000 es: {probabilidad_normal_perdida * 100:.2f}%")

probabilidad_normal_superavit = 1 - norm.cdf(ventas_superavit, mu, sigma)
print(f"La probabilidad de que las ventas diarias superen los $900.000 es: {probabilidad_normal_superavit * 100:.12f}%")

probabilidad_normal_ingreso_aceptable = (
    norm.cdf(ventas_aceptables[1], mu, sigma) - norm.cdf(ventas_aceptables[0], mu, sigma)
)

print(f"La probabilidad de que las ventas diarias estén entre $400.000 y $600.000 es: {probabilidad_normal_ingreso_aceptable * 100:.2f}%")

'''
Exponencial -> expon
Un servidor (maquina que recibe petciones y manda respuestas) falla en promedio cada 60 días
-> Saber la probabilidad de que la proxima falla ocurra dentro de 90 días
-> Saber la probabilidad de que la proxima falla sea en los primeros 30 días
'''

lam = 1/60
tiempo_90 = 90
tiempo_30 = 30

probabilidad_expon_fallo_90 =  1 - expon.cdf(tiempo_90, scale=1/lam)
print(f"La probabilidad de que la próxima falla ocurra dentro de 90 días es: {probabilidad_expon_fallo_90 * 100:.2f}%")

probabilidad_expon_fallo_30 = expon.cdf(tiempo_30, scale=1/lam)
print(f"La probabilidad de que la próxima falla sea en los primeros 30 días es: {probabilidad_expon_fallo_30 * 100:.2f}%")


labels = ['Lote Aceptable', 'Lote Crítico']
valores = [probabilidad_lote_aceptable * 100, probabilidad_lote_critico * 100]

plt.bar(labels, valores, color=['#4565ac', '#952495'])
plt.title('Probabilidad de tipos Lotes')
plt.ylabel('Probabilidad (%)')
plt.ylim(0, 100)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('probabilidad_lotes.png')

'''
Hexadecimal -> hex

base 16 -> Puede tomar 16 valores

Rojo
0 -> 0-9a-f -> 0 ausencia f maxima presencia
0 -> 
Verde
0 -> Tono 
0 -> Saturación
Azul
0
0
alpha -> Nivel de transparencia (0-f 0-f  -> 0-255)
00 -> Transparente
ff -> Opaco 



FF0000 -> Rojo máximo -> f00 -> ff 00 00
00FF00 -> Verde máximo
0000FF -> Azul máximo
FFFFFF -> Blanco (todos los colores al máximo)
000000 -> Negro (ausencia de color)
'''