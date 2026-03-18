import math

catetoOp = float(input('Comprimento do cateto oposto: '))
catetoAdj = float(input('Comprimento do cateto adjacente: '))
hipotenusa = math.hypot(catetoOp, catetoAdj)
# hipotenusa = math.sqrt((catetoOp ** 2) + (catetoAdj ** 2))

print(f'A hipotenusa vai medir {hipotenusa:.2f}')

