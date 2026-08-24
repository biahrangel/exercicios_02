# Uma empresa estabelece uma meta de R$ 15.000 em vendas para cada vendedor. 
#Crie um algoritmo que permita registrar o total de vendas de cada vendedor e 
# informar o percentual de atingimento da meta de cada um. 
# Após mostrar cada percentual, o algoritmo deve perguntar ao usuário se deseja continuar. 
# O programa deverá permitir novos registros, até que o próprio usuário interrompa.

meta = 15000
continuar = "S"

while continuar == "S":
    valor_vendas = float (input('\nValor das vendas: R$ '))
    percentual = (valor_vendas / 15000) * 100
    print (f'percentual de vendas: {percentual}')
    continuar = input('voce deseja continuar? [S/N] ').upper()




