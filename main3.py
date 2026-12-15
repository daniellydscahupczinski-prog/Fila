print("==== Sistema de Time-Sharing ====")

clock = int(input("\nDigite o clock do processador: "))
quantidade = int(input("Digite a quantidade de Jobs: "))

jobs = []

for i in range(quantidade):
    tempo_duracao = int(input(f"Digite o tempo do Job {i + 1}: ")) #aqui é so pra n iniciar como job0
    jobs.append(tempo_duracao)

while any(job > 0 for job in jobs): # enquanto qualquer job for maior que 0 continue

    for i in range(quantidade):

        if jobs[i] > 0:
            tempo = min(clock, jobs[i])
            jobs[i] -= tempo

            print(f"\nJob {i + 1} executou por {tempo} ms")
            print(f"Tempo restante: {jobs[i]} ms")

print("\nTodos os Jobs foram finalizados!")