nome_missao = "Missão Orion"
nome_equipe = "Pedro"

dados_missao = [
    [24, 92, 88, 96, 90],
    [27, 80, 72, 94, 85],
    [31, 65, 58, 91, 70],
    [36, 42, 38, 87, 55],
    [39, 28, 19, 78, 35],
    [34, 55, 32, 82, 50]
]

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional"
]

def analisar_temperatura(valor):
    if valor < 18:
        return "ATENÇÃO", 1
    elif valor <= 30:
        return "NORMAL", 0
    elif valor <= 35:
        return "ATENÇÃO", 1
    else:
        return "CRÍTICO", 2

def analisar_comunicacao(valor):
    if valor < 30:
        return "CRÍTICO", 2
    elif valor < 60:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0

def analisar_bateria(valor):
    if valor < 20:
        return "CRÍTICO", 2
    elif valor < 50:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0

def analisar_oxigenio(valor):
    if valor < 80:
        return "CRÍTICO", 2
    elif valor < 90:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0

def analisar_estabilidade(valor):
    if valor < 40:
        return "CRÍTICO", 2
    elif valor < 70:
        return "ATENÇÃO", 1
    else:
        return "NORMAL", 0

def classificar_ciclo(risco):
    if risco <= 2:
        return "MISSÃO ESTÁVEL"
    elif risco <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"

def gerar_recomendacao(risco):
    if risco <= 2:
        return "Manter operação normal."
    elif risco <= 5:
        return "Monitorar sistemas em atenção."
    else:
        return "Ativar plano de contingência."

def analisar_tendencia(primeiro, ultimo):
    if ultimo > primeiro:
        return "A missão apresentou tendência de piora."
    elif ultimo < primeiro:
        return "A missão apresentou tendência de melhora."
    else:
        return "A missão permaneceu estável."

riscos_ciclos = []
pontuacao_areas = [0, 0, 0, 0, 0]

print("=" * 60)
print("MISSION CONTROL AI")
print("=" * 60)
print("Missão:", nome_missao)
print("Equipe:", nome_equipe)
print()

for i, ciclo in enumerate(dados_missao, start=1):

    temp_status, temp_p = analisar_temperatura(ciclo[0])
    com_status, com_p = analisar_comunicacao(ciclo[1])
    bat_status, bat_p = analisar_bateria(ciclo[2])
    oxi_status, oxi_p = analisar_oxigenio(ciclo[3])
    est_status, est_p = analisar_estabilidade(ciclo[4])

    risco = temp_p + com_p + bat_p + oxi_p + est_p

    riscos_ciclos.append(risco)

    pontuacao_areas[0] += temp_p
    pontuacao_areas[1] += com_p
    pontuacao_areas[2] += bat_p
    pontuacao_areas[3] += oxi_p
    pontuacao_areas[4] += est_p

    print("-" * 60)
    print(f"CICLO {i}")
    print("-" * 60)

    print(f"Temperatura: {ciclo[0]}°C - {temp_status}")
    print(f"Comunicação: {ciclo[1]}% - {com_status}")
    print(f"Bateria: {ciclo[2]}% - {bat_status}")
    print(f"Oxigênio: {ciclo[3]}% - {oxi_status}")
    print(f"Estabilidade: {ciclo[4]}% - {est_status}")

    print("Pontuação de risco:", risco)
    print("Classificação:", classificar_ciclo(risco))
    print("Recomendação:", gerar_recomendacao(risco))
    print()

media_temp = sum(l[0] for l in dados_missao) / len(dados_missao)
media_com = sum(l[1] for l in dados_missao) / len(dados_missao)
media_bat = sum(l[2] for l in dados_missao) / len(dados_missao)
media_oxi = sum(l[3] for l in dados_missao) / len(dados_missao)
media_est = sum(l[4] for l in dados_missao) / len(dados_missao)

maior_risco = max(riscos_ciclos)
ciclo_critico = riscos_ciclos.index(maior_risco) + 1

risco_medio = sum(riscos_ciclos) / len(riscos_ciclos)

area_mais_afetada = areas_monitoradas[
    pontuacao_areas.index(max(pontuacao_areas))
]

print("=" * 60)
print("RELATÓRIO FINAL")
print("=" * 60)

print("Missão:", nome_missao)
print("Equipe:", nome_equipe)

print(f"Média de temperatura: {media_temp:.2f}°C")
print(f"Média de comunicação: {media_com:.2f}%")
print(f"Média de bateria: {media_bat:.2f}%")
print(f"Média de oxigênio: {media_oxi:.2f}%")
print(f"Média de estabilidade: {media_est:.2f}%")

print(f"Ciclo mais crítico: {ciclo_critico}")
print(f"Maior pontuação de risco: {maior_risco}")
print(f"Risco médio da missão: {risco_medio:.2f}")

print(analisar_tendencia(
    riscos_ciclos[0],
    riscos_ciclos[-1]
))

print("\nPontuação acumulada por área:")

for area, pontos in zip(areas_monitoradas, pontuacao_areas):
    print(f"{area}: {pontos} pontos")

print("\nÁrea mais afetada:", area_mais_afetada)

print("\nClassificação final da missão:")
print(classificar_ciclo(round(risco_medio)))

print("\nConclusão:")
print("A Missão Orion foi monitorada com sucesso pelo sistema Mission Control AI.")
