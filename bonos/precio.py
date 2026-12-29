def valor_presente(monto, tasa, anios):
    return monto/((1+ tasa) **anios)

print(valor_presente(500, 0.08, 3))
pago1=valor_presente(10,0.12,1)
pago2=valor_presente(10,0.12,2)
pago3=valor_presente(110,0.12,3)
print(pago1+pago2+pago3)