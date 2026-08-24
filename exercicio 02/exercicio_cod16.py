# Uma instituição de ensino utiliza duas avaliações para calcular a média dos alunos. 
# O aluno também pode realizar uma avaliação optativa para tentar melhorar seu resultado. 
# Crie um algoritmo que solicite as duas notas das avaliações e a nota da avaliação optativa. 
# Caso o aluno não tenha realizado a avaliação optativa, informe o valor -1. 
# Caso tenha realizado, informe normalmente a nota obtida. 
# Quando a avaliação optativa for realizada, sua nota deverá substituir a menor nota entre as duas avaliações. 
# Ao final, calcule e informe a média do semestre e a situação do aluno, de acordo com os critérios: 

# Aprovado: média maior ou igual a 6,0;  

# Exame: média maior ou igual a 3,0 e menor que 6,0;  

# Reprovado: média menor que 3,0. 

av1 = float (input('Digite a nota da avaliacao 1: '))
av2 = float (input('Digite a nota da avaliacao 2: '))
optativa = float (input('Digite a nota da avaliacao optativa, caso nao tenha feito, adicione -1: '))
media = (av1 + av2) / 2


if av1 < av2:
    av1 = optativa

else:
    av2 = optativa

print(f'notas atualizadas: {av1} e {av2}')

if media >= 6:
   print(f'{media}: aluno aprovado')
elif media >= 3:
    print(f'{media}: o aluno deverá fazer o exame')
else:
    print(f'{media}: aluno reprovado')