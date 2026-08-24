# Uma empresa deseja calcular o reajuste salarial de seus funcionários. 
# O reajuste aplicado é de 10% sobre o salário atual. 
# Crie um algoritmo que permita informar o salário de cada funcionário e apresente o valor do salário reajustado. 
# Após cada cálculo, pergunte ao usuário se deseja continuar. O programa deverá permitir o cálculo para outros funcionários, 
# enquanto o usuário desejar. 

continuar = 'S'

while continuar == 'S':
    salario_atual = float (input('\ndigite o seu salario atual: R$ '))
    aumento = (salario_atual * 10) / 100
    print(f'aumento: R$ {aumento}')
    salario_ajustado = salario_atual + aumento 
    print (f'salario ajustado: R$ {salario_ajustado}')
    continuar = (input('Deseja continuar? [S/N] ')).upper()