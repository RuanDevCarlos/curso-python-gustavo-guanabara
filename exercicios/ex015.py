# dia = 60 / km = 0.15
dias = float(input('Dias alugado: '))
km = float(input('KM rodados: '))

preco = (dias * 60) + (km * 0.15)

print(f'O preço do aluguel ficou em R${preco:.2f}')