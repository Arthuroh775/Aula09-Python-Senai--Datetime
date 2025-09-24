import datetime as dt 

# agora = dt.datetime.now() # data e hora e segundos 
# print ("Horário nesse momento : " ,agora)

# hoje = dt.datetime.today() # somente a data
# print("Data de Hoje : ",hoje)

# =========================
# data1 = dt.date(2025,9,23)
# print(data1)

# hora1 = dt.time(14,20,45)
# print(hora1)
# =======================

# agora = dt.datetime.now() 
# print ("Ano: " ,agora.year) # ver somente o ano

# agora = dt.datetime.now() 
# print ("mês: " ,agora.month) # ver somente o mês
# agora = dt.datetime.now() 
# print ("Ano: " ,agora.day) # ver somente o dia
# agora = dt.datetime.now() 
# print ("Ano: " ,agora.hour) # ver somente a hora

hoje = dt.date.today() #operações com datas 
futuro = hoje + dt.timedelta(days = 10)# adiciona 10 dias a data de hoje
# print("Daqui 10 dias: ",futuro)

# passado = hoje - dt.timedelta(days = 10)# subtrai 10 dias a data de hoje
# print("Há 10 dias: ",passado)

diferenca = futuro - hoje # diferença entre datas
print("Diferença entre datas: ",diferenca.days) # mostra a diferença em dias