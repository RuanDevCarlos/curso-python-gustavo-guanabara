import random
alunos = []

alunos.append(str(input('Primeiro aluno: ')))
alunos.append(str(input('Segundo Aluno: ')))
alunos.append(str(input('Terceiro Aluno: ')))
alunos.append(str(input('Quarto Aluno: ')))

escolhido = random.choice(alunos)
print(f'O aluno escolhido foi {escolhido}')