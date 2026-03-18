import random

print('-'*50)
print('Vou pensar em número entre 0 e 5. Tente advinhar...')
print('-'*50)

aposta = int(input('Em que número eu pensei? '))
num = random.randrange(6)

if aposta == num:
    print(f'Eu pensei no núemro {num}, PARABÉNS, VOCÊ ACERTOU O NÚMERO!!!')
else:
    print(f'Eu pensei no número {num} que pena, quem sabe na próxima')