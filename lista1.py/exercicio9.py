km_perc = int(input(' quilometragem percorrida:'))
dias_alg = int(input('dias em que o veiculo ficou alugado:'))
valor_dia= 60
valor_km = 0.15
total_perc=km_perc * valor_km
dias = dias_alg * valor_dia
total_a_pagar= dias + total_perc
print(f'o valor total a pagar é de {total_a_pagar} reais, sendo {total_perc} reais pela quilometragem e {dias} pelos dias em que o veiculo ficou alugado')