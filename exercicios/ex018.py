import math

angulo = float(input('Digite o ângulo que você deseja: '))
radianos = math.radians(angulo)

seno = math.sin(radianos)
cosseno = math.cos(radianos)
tangente = math.tan(radianos)

print(f'O ângulo de {angulo:.1f}º tem o SENO de {seno:.2f}')
print(f'O ângulo de {angulo:.1f}º tem o COSSENO de {cosseno:.2f}')
print(f'O ângulo de {angulo:.1f}º tem a TANGENTE de {tangente:.2f}')