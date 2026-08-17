saldo=1000
opcao = ""

while opcao !="0" :
    print()
    print("---Caixa eletronico---")
    print("1 Ver saldo")
    print("2 depositar")
    print("3 sacar")
    print("0 Sair")
    print ()

    opcao = input("escolha a opção: ")
    if opcao=="1":
        print("seu saldo é:",saldo)
        if saldo >= 0:
            print(saldo)
        else:
            print("saldo insuficiente")    
    if opcao=="2":
        deposito=int(input("valor do deposito:"))
        saldo = saldo+deposito
        print("Deposito realizado!")
    if opcao=="3":
        saque=int(input("valor do saque:"))    
        saldo = saldo-saque
        print("saque realizado!")



print("volte sempre!")