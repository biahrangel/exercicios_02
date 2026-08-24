# Crie um algoritmo que solicite três números inteiros ao usuário e organize os valores em ordem crescente. 
# Ao final, informe os três números organizados do menor para o maior. 
# Caso os três números informados sejam iguais, informe que os valores são iguais. 

num1 = int (input('Digite o primeiro numero inteiro: '))
num2 = int (input('Digite o segundo numero inteiro: '))
num3 = int (input('Digite o terceiro numero inteiro: '))

if num1 == num2 and num2 == num3:
    print("Os valores são iguais.")

else:
    if num1 > num2:
        temporario = num1
        num1 = num2
        num2 = temporario

    if num2 > num3:
        temporario = num2
        num2 = num3
        num3 = temporario

    if num1 > num2:
        temporario = num1
        num1 = num2
        num2 = temporario


    print(f"Ordem crescente: {num1}, {num2}, {num3}")