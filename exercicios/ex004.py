# Faça um programa que leia algo e imprima seu tipo primitivo e todas as suas informações

algo = str(input('Digite algo: '))

print(f'o seu input é do tipo {type(algo)}')
print(f'O seu input é alfanumerico? {algo.isalnum()}')
print(f'O seu input é alfabético? {algo.isalpha()}')
print(f'O seu input é decimal? {algo.isdecimal()}')
print(f'O seu input são digitos? {algo.isdigit()}')
print(f'O seu input é um indentificador válido? {algo.isidentifier()}')
print(f'O seu input é minusculo? {algo.islower()}')
print(f'O seu input são números? {algo.isalnum()}')
print(f'O seu input é imprimivel? {algo.isprintable()}')
print(f'O seu input são espaços vazios? {algo.isspace()}')
print(f'O seu input é um título válido? {algo.istitle()}')
print(f'O seu input é maiusculo? {algo.isupper()}')
print(f'O seu input são ASCII? {algo.isascii()}')