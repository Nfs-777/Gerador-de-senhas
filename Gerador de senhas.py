import random

senha = ''
caracteres = 'aeiouzbcvbnmhljkrtyq159753438@#$%'
qtd_caracteres = int(input('Informe a quantidade de caracteres: '))

for digito in range(qtd_caracteres):
    aleatorio = random.choice(caracteres)
    senha += aleatorio

print('__________________')
print(senha)
print('__________________')