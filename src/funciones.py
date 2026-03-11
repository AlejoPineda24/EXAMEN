def calcular_prom_notas(notas):
    if len(notas) == 0:
        return 0
    return round(sum(notas) / len(notas), 2)