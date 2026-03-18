nome = str(input('Digite seu nome completo: ')).strip()
nomeParte = nome.split()

print(f'Seu nome em maiúsculas é {nome.upper()}')
print(f'Seu nome em minúsculas é {nome.lower()}')
print(f'O seu nome tem ao todo {len(nome)-nome.count(' ')} letras')
print(f'O seu primeiro nome é {nomeParte[0]} e ele tem {len(nomeParte[0])} letras')

