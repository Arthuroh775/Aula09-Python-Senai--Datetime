# 1. Sistema de empréstimo de livros

# Entrada: data de devolução do livro (dd/mm/aaaa).

# Processamento:

# Calcular quantos dias faltam para devolver ou se já passou da data.

# Saída:

# “Você tem X dias para devolver.”

# “O livro está atrasado em X dias!”

# “O livro vence hoje!”

# 2. Calculadora de Idade (em anos)

# Crie um programa em Python que solicite ao usuário sua data de nascimento no formato dd/mm/aaaa.
# O programa deve:

# Ler a data informada.

# Calcular a idade considerando apenas a diferença entre o ano atual e o ano de nascimento (sem verificar
# se o aniversário já ocorreu no ano corrente).

# Exibir a idade em anos completos na tela.

import datetime as dt
hoje = dt.datetime.today()

devolucao =input("Digite a data de devolução do seu livro (dd/mm/aaaa):")
data_def = dt.datetime.strptime(devolucao, '%d/%m/%Y').date()

print(f"A data de hoje é : {hoje.strftime('%d/%m/%Y')}")
diferenca = data_def - hoje.date() 
print(f"Falta {diferenca.days} dias para devolver o seu livro ")

if diferenca.days < 0 : 
    print ("A sua devolução está atrasada")
elif diferenca.days > 0 and diferenca.days <= 5:
    print("A sua devolução está próxima, daqui uns dias")
elif diferenca.days > 5 : 
    print("A sua devolução vai demorar um pouco ")
else: 
    print("A sua devolução será hoje ")