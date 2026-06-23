compra = float(input("Digite o valor da compra: "))
desconto = compra - (compra * 0.5) if compra >= 100 else compra - (compra * 0.25) if compra >= 50 else compra
print(desconto)