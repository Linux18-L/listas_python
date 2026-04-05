marfim = int(input('quilo do marfin:'))
desconto = int(input('porcentual do desconto'))
quilo = 2600
valor_do_marfim = marfim* quilo
print(F'preço do marfim a pagar: {valor_do_marfim}')
desconto = valor_do_marfim*(desconto/100)
total_a_pagar = valor_do_marfim - desconto
print(f'total a pagar: {total_a_pagar}, com desconto aplicado de: {desconto}')
