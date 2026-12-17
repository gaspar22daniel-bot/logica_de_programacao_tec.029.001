# entrada de dados
nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
altura = input("Digite sua altura: ").replace(",", ".")
print ()
# conversão de tipos
idade = int(idade)
altura = float(altura)
print ()
# saida de dados
print (f"nome: {nome} - tipo: {type(nome)}")
print (f"idade: {idade} - tipo: {type(idade)}")
print (f"altura: {altura} - tipo: {type(altura)}")
