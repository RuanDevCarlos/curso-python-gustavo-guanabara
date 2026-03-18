import math

largura = float(input('Largura da parede: '))
altura = float(input('Altura da parede: '))
area = largura * altura
baldes = math.ceil(area / 2)

print(f'Serão necesários {baldes:.0f} baldes de tinta!')
