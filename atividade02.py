# 2. Calculadora de Idade (em anos)

# Crie um programa em Python que solicite ao usuário sua data de nascimento no formato dd/mm/aaaa.
# O programa deve:

# Ler a data informada.

# Calcular a idade considerando apenas a diferença entre o ano atual e o ano de nascimento (sem verificar
# se o aniversário já ocorreu no ano corrente).

# Exibir a idade em anos completos na tela.

import datetime as dt 

hoje = dt.datetime.today()
nascimento = input("Digite sua data de nascimento (dd/mm/aaaa): ")
naci_data = dt.datetime.strptime(nascimento,'%d/%m/%Y').date()
age = hoje.year - naci_data.year
print(f"Você nasceu {nascimento} , logo vc tem {age} anos ")