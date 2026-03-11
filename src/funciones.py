def calcular_prom_notas(notas):
    if len(notas) == 0:
        return 0

    notas_validas = [n for n in notas if 0 <= n <= 5]

    if len(notas_validas) == 0:
        return 0

    return round(sum(notas_validas) / len(notas_validas), 2)