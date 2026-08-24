# Crie um algoritmo que solicite dois números ao usuário e compare os valores informados. 
# Ao final, informe qual é o maior e qual é o menor número. 
# # Caso os dois números sejam iguais, informe que os valores são iguais.

num1 = float (input('Digite o primeiro numero: '))
num2 = float (input('Digite o segundo numero: '))

if num1 > num2:
    print('numero 1 é maior que numero 2')
elif num2 > num1:
    print('numero 2 é maior que numero 1')
elif num1 == num2:
    print('os numeros sao iguais')