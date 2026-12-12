fila = [0, 0, 0, 0, 0, 0]
filapri = [0, 0, 0, 0, 0, 0]

print("=== Gerenciamento de Fila ===")

while True:
    print("1 - Add um cliente")
    print("2 - Add um cliente prioritario")
    print("3 - Atender o cliente")
    print("4 - Mostrar fila")
    print("5 - Sair")

    opcao = int(input("Digite uma opcao: "))

    if opcao == 1:
        for i in range(6):
            if fila[i] == 0:
                nome = input("Digite o nome: ")
                fila[i] = nome
                print("Cliente adicionado na fila")
                break
        else:
            print("A fila esta cheia.")

    elif opcao == 2:
        for i in range(6):
            if filapri[i] == 0:
                nome = input("Digite o nome: ")
                filapri[i] = nome
                print("Cliente adicionado a fila prioritaria")
                break
        else:
            print("A fila prioritaria esta cheia")

    elif opcao == 3:
        if filapri[0] != 0:
            atendido = filapri[0]
            print(f"Cliente prioritario atendido, {atendido}")

            for i in range(5):
                filapri[i] = filapri[i + 1]

            filapri[5] = 0

        elif fila[0] != 0:
            atendido = fila[0]
            print(f"Cliente atendido, {atendido}")

            for i in range(5):
                fila[i] = fila[i + 1]

            fila[5] = 0

        else:
            print("As filas estao vazias!")

    elif opcao == 4:
        print("Fila prioritaria:")
        for i in filapri:
            if i != 0:
                print(i)

        print("Fila normal:")
        for i in fila:
            if i != 0:
                print(i)

    elif opcao == 5:
        print("Encerrando...")
        break

    else:
        print("Opcao invalida")