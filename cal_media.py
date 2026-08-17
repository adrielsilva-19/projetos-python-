opcao=""
resultado = None
medias = []
while opcao !="0":
    print()
    print("---Calcule sua média---")
    print("1 calcular")
    print("2 Apresentar média ja calculada")
    print("3 Apresentar todas as médias")
    print("0 Sair")
    print ()
    opcao = input("escolha a opção: ")
    
    if opcao =="1":
        print()
        n1=float(input("Digite Sua nota do 1° Bimestre:"))
        n2=float(input("Digite Sua nota do 2° Bimestre:"))
        n3=float(input("Digite Sua nota do 3° Bimestre:"))
        n4=float(input("Digite Sua nota do 4° Bimestre:"))

        resultado=(n1+n2+n3+n4)/4
        medias.append(resultado) 
        print("------------------------")
        print("Sua média é:",resultado)
        print("------------------------")
        if resultado <5:
            print("Reprovado")
        elif resultado ==5:
            print("na média")   
        else:
            print("aprovado")

    elif opcao =="2":
        if resultado is not None:
            print("------------------------")
            print("Sua média é:",resultado)
            print("------------------------")
        else:
            print()
            print("xxxxx--Média não calculada.--xxxxx")
            print()
    elif opcao =="3":
        print("-------------------")  
        print("--- Todas as médias ---")      
        for media in medias:
            if media < 5:
                situacao = "Reprovado"
            elif media == 5:
                situacao = "Na média"
            else:
                situacao = "Aprovado"
            print("Média:", media, "-", situacao)
        print("-------------------")
    elif opcao =="0":
        print()
        print("programa encerrado.")
        print()
    else:
        print()
        print("xxxxx--opção invalida.--xxxxx")    
        print()
       