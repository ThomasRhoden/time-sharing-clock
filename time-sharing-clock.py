# Lê o intervalo de tempo (quantum/clock) em milissegundos que cada job pode usar por ciclo
clock = int(input("Clock do processador (ms): "))
# Lê a quantidade total de jobs que serão escalonados
qtd_jobs = int(input("Quantidade de jobs: "))
# Lista para armazenar a duração restante de cada job
jobs = []

# Lê a duração inicial de cada job e adiciona na lista
for i in range(qtd_jobs):
    duracao = int(input(f"Duração do Job {i + 1} (ms): "))
    jobs.append(duracao)

# Inicia o contador de ciclos de execução a partir de 1
ciclo = 1

# Continua executando enquanto a soma dos tempos restantes de todos os jobs for maior que 0
while sum(jobs) > 0:
    print(f"\n--- Ciclo {ciclo} ---")

    # Percorre todos os jobs da lista na ordem de chegada (Time-Sharing / Round-Robin)
    for i in range(len(jobs)):
        # Executa apenas os jobs que ainda têm tempo restante maior que 0
        if jobs[i] > 0:
            # Usa no máximo o valor do clock ou o tempo que falta para terminar o job
            tempo = min(clock, jobs[i])
            # Desconta o tempo executado da duração restante do job
            jobs[i] -= tempo
            # Exibe quanto o job rodou neste ciclo e quanto ainda resta
            print(f"Job {i + 1} executou por {tempo}ms | Restante: {jobs[i]}ms")

    # Avança para o próximo ciclo após a rodada de todos os jobs
    ciclo += 1

# Exibe a mensagem final quando todos os jobs chegam a 0ms
print("\nTodos os jobs foram concluídos!")