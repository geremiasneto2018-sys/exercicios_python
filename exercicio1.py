velocidade = float(input("Digite a velocidade do carro: "))

if velocidade > 80:
     multa = (velocidade - 80) * 7
     print("Voce foi multado!")
     print("Valor da multa: R$", multa)
else:     
     print("Boa viagem!  Dirija com seguranca")