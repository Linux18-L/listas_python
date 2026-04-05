cig_por_dia = int(input('quantos cigarros voce fuma por dia ?'))
ano_fum= int(input('e faz quanto tempo que voce fuma? responda em anos:'))
total_cig = cig_por_dia * 365 * ano_fum
min_perdidos = total_cig * 10
min_total_do_dia = 1440
dias_perdidos = min_perdidos/min_total_do_dia
print(f'voce perdeu um total de {dias_perdidos} dias por conta do uso de cigarros')
