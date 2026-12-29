def valor_presente(monto, tasa, anios):
    return monto/((1+ tasa) **anios)

print(valor_presente(500, 0.08, 3))