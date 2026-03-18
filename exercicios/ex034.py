salario = float(input('Digite o salário atual R$: '))

if salario <= 1250:
    aumento = salario * 1.15
else:
    aumento = salario * 1.10

print(f'O salário de  R${salario:.2f} agora será de R${aumento:.2f}')
