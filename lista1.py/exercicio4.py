salario = int(input ( 'salario:'))
porcentagem = int(input(' porcentagem'))
X = porcentagem/100
aumento = X * salario
novo_salario = aumento + salario
print(f"Aumento de: {aumento}. Salário atualizado: {novo_salario}")