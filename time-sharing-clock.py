# Lê o intervalo de tempo (quantum/clock) em milissegundos que cada job pode usar por vez
clock = int(input("Clock do processador (ms): "))
# Lê o tempo total necessário para concluir o primeiro job
job1 = int(input("Duração do Job 1 (ms): "))
# Lê o tempo total necessário para concluir o segundo job
job2 = int(input("Duração do Job 2 (ms): "))

# Inicia o contador de ciclos de execução a partir do 1
ciclo = 1

# Continua o loop enquanto pelo menos um dos jobs ainda tiver tempo restante
while job1 > 0 or job2 > 0:
    # Exibe o número do ciclo atual na tela
    print(f"\n--- Ciclo {ciclo} ---")
    
    # Verifica se o Job 1 ainda precisa de processamento
    if job1 > 0:
        # Executa no máximo o valor do clock ou o que sobrou do Job 1 (evita tempo negativo ao comparar com min)
        tempo = min(clock, job1)
        # Subtrai o tempo executado da duração restante do Job 1
        job1 -= tempo
        # Mostra quanto o Job 1 rodou neste passo e quanto falta
        print(f"Job 1 executou por {tempo}ms | Restante: {job1}ms")
        
    # Verifica se o Job 2 ainda precisa de processamento
    if job2 > 0:
        # Executa no máximo o valor do clock ou o que sobrou do Job 2
        tempo = min(clock, job2)
        # Subtrai o tempo executado da duração restante do Job 2
        job2 -= tempo
        # Mostra quanto o Job 2 rodou neste passo e quanto falta
        print(f"Job 2 executou por {tempo}ms | Restante: {job2}ms")
        
    # Avança para o próximo ciclo após a rodada dos jobs
    ciclo += 1

# Exibe a mensagem final quando ambos os jobs chegam a 0ms
print("\nTodos os jobs foram concluídos!")