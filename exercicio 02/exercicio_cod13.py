# Desenvolva um programa que solicite o valor de um ingresso e permita ao usuário escolher o tipo de entrada. 
# As opções disponíveis são: 

# 1 - Inteira (sem desconto);  

# 2 - Meia entrada (50% de desconto);  

# 3 - Promoção (30% de desconto).  

# De acordo com a opção escolhida, o programa deve calcular e exibir o valor final do ingresso. 
#Caso o usuário informe uma opção inválida, o programa deve exibir uma mensagem informando o erro. 


valor_ingresso = float (input('Digite o valor do ingresso: R$ '))
print("""
[1] inteira
[2] meia_entrada 
[3] promocao
""")

inteira = valor_ingresso
meia_entrada = (valor_ingresso * 50) / 100
promocao = (valor_ingresso * 30) / 100

opcao = int (input('Digite a opcao: '))
match opcao: 
    case 1:
        print('inteira')
        print(f'valor a pagar: R$ {inteira}')
    case 2:
        print('meia entrada')
        print(f'valor a pagar: R$ {meia_entrada}')
    case 3:
        print('promocao')
        print(f'valor a pagar: {promocao}')
    case _:
        print ('opcao invalida')
    