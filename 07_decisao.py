# entrada de dados
nome = input('Digite seu nome: ').strip().title()
idade = int(input('Digite sua idade: '))
# ê de decisão
if idade >= 18:
    print(f'{nome} é maior de idade')
else:
    print(f'{nome} não é maior de idade')
