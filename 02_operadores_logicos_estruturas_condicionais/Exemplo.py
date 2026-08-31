#AULA: OPERADORES LÓGICOS E ESTRUTURAS CONDICIONAIS
# 1. OPERADORES LÓGICOS

#and
#Todas as condições precisam ser verdadeiras.

idade = 20
possui_carteira = True

resultado = idade >= 18 and possui_carteira
print(resultado)

#or
#Pelo menos uma condição precisa ser verdadeira

idade = 16
acompanhado = True

resultado = idade >= 18 and acompanhado
print(resultado)

#not
#inverte o resultado de uma condição.

aluno_matriculado = True
print(not aluno_matriculado)

