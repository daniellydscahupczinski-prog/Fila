print("==== Sistema de Time-Sharing ====")

clock = int(input("\nDigite o clock do processador: "))
job1 = int(input("Digite o tempo do job1: "))
job2 = int(input("Digite o tempo do job2: "))

jobs = [job1, job2]

while jobs[0] > 0 or jobs[1] > 0:
    if jobs[0] > 0:
        tempo = min(clock, jobs[0]) # Escolhe o menor tempo dentre os dois
        jobs[0] -=tempo # aqui é o job1 sendo subtraido pelo tempo minimo de antes
        print("Job 1 executou por", tempo, "ms")

    if jobs[1] > 0:
        tempo = min(clock, jobs[1])
        jobs[1] -= tempo
        print("O job2 executou por", tempo, "ms")

print("Todos os jobs foram finalizados!")

