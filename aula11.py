#precedencia entre os operadores aritmeticos

#1. (n + n ) 
# primeira coisa que sera executada serao dentro de parenteses

#2.**
#depois a exponenciação 

#3.* / // %
#depois a multiplicacao, a divisao , a divisao inteira e o modulo 

#4.+ - 
# e por fim temos a adição e a subtração 

conta_1 = (2+2) ** (8+2)
print(conta_1)
print('Qualquer coisa')

conta_2 = (2+(0.5+0.5)) * 5 + 5 
print(conta_2)
#como tem numeros decimais na linha retorna como um float no terminal 

#Os parenteses sempre sao executados de dentro pra fora
#Os mais internos são mais executados primeiro depois os externos 
#Assim por diante...