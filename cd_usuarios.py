usuarios=[]
opcao=""
nome=None

while opcao != "0":
    print ()
    print ("1 - entrar com nome de usuario")
    print ("2 - mostrar todos usuarios")
    print ("3 - remover usuarios")
    print ("0 - sair")
    opcao = input("escolha sua opção: ")
    
    if opcao == "1":
        nome=str(input("Digite seu nome de usuario: "))
        usuarios.append(nome)
    
    elif opcao =="2":
        for i in range (len(usuarios)):
            print(i+1,"-",usuarios[i])
    
    elif opcao =="3":
        escolha=int(input("escolha usuario à remover:"))
        posicao = escolha -1
        usuarios.pop(posicao)
        
    elif opcao == "0":
        print ("programa encerrado")
    else:
        print("opção invalida")
