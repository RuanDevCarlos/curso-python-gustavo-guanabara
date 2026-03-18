import random
alunos = []

for i in range(4):
    nome = str(input(f'{i+1}º aluno: '))
    alunos.append(nome)

random.shuffle(alunos)

print(alunos)