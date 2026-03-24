real = float(input("Quanto dinheiro voce tem na carteira? R$ "))
cotacao_dolar = 5.00
dolar = real / cotacao_dolar
print(f"Com R${real:.2f} voce pode comprar US${dolar:.2f}")
