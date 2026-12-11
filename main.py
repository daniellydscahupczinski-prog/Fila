fila = [0, 0, 0, 0, 0, 0]

print("=== Gerenciamento de Fila ===")

while True:
    print("1 - Add um cliente")
    print("2 - Atender o cliente")
    print("3 - Mostrar fila")
    print("4 - Sair")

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
        if fila[0] != 0:
            atendido = fila[0]
            print(f"Cliente atendido, {atendido}")

            for i in range(5):
                fila[i] = fila[i + 1]

            fila[5] = 0

        else:
            print("A fila esta vazia!")

    elif opcao == 3:
        for i in fila:
            if i != 0:
                print(i)

    elif opcao == 4:
        print("Encerrando...")
        break

    else:
        print("Opcao invalida")