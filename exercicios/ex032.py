from datetime import datetime

ano = str(input('Que ano quer analisar? Coloque 0 para analisar o ano atual: '))

if ano == '0':
    ano = datetime.now().strftime("%Y")

if ano[2:] == '00' and int(ano) % 400 == 0:
    print(f'{ano} é Bissexto')
elif ano[2:] != '00' and int(ano) % 4 == 0:
    print(f'{ano} é Bissexto')
else:
    print(f'{ano} não é Bissexto')


