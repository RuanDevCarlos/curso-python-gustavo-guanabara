km = float(input('Qual é a distãncia da viagem? '))

if km < 200:
    preco = km * 0.50
else:
    preco = km * 0.45
    
print(f'Você está prestes a começar uma viagem de {km:.1f}km')
print(f'O preço da sua passagem será de R${preco:.2f}')
