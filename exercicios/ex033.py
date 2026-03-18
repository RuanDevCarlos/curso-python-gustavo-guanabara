numeros = []

for i in range(3):
    num = int(input(f'Insira o {i+1}º numero: '))
    numeros.append(num)

maior = max(numeros)
menor = min(numeros)

print(f'O maior valor foi {maior}')
print(f'O menor valor foi {menor}')
