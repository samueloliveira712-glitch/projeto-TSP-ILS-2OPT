
import math
import random
import time
import statistics


def ler_instancia(caminho):
    coordenadas = []
    lendo_coordenadas = False

    with open(caminho, "r") as arquivo:
        for linha in arquivo:
            linha = linha.strip()

            if linha == "NODE_COORD_SECTION":
                lendo_coordenadas = True
                continue

            if linha == "EOF":
                break

            if lendo_coordenadas:
                partes = linha.split()

                identificador = int(partes[0])
                x = float(partes[1])
                y = float(partes[2])

                coordenadas.append((identificador, x, y))

    coordenadas.sort(key=lambda cidade: cidade[0])

    return [(x, y) for identificador, x, y in coordenadas]


def calcular_distancia(cidade1, cidade2):
    x1, y1 = cidade1
    x2, y2 = cidade2

    distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    return int(distancia + 0.5)


def calcular_custo(rota):
    distancia_total = 0

    for i in range(len(rota)):
        cidade_atual = rota[i]
        proxima_cidade = rota[(i + 1) % len(rota)]

        distancia_total += calcular_distancia(
            cidade_atual, proxima_cidade
        )

    return distancia_total


def gerar_solucao_inicial(cidades):
    rota = cidades.copy()
    random.shuffle(rota)

    return rota


def busca_local_2opt(rota):
    melhorou = True

    while melhorou:
        melhorou = False
        n = len(rota)

        for i in range(n - 1):
            for j in range(i + 2, n):

                if i == 0 and j == n - 1:
                    continue

                a = rota[i]
                b = rota[(i + 1) % n]
                c = rota[j]
                d = rota[(j + 1) % n]

                distancia_antiga = (
                    calcular_distancia(a, b)
                    + calcular_distancia(c, d)
                )

                distancia_nova = (
                    calcular_distancia(a, c)
                    + calcular_distancia(b, d)
                )

                if distancia_nova < distancia_antiga:
                    rota[i + 1:j + 1] = reversed(
                        rota[i + 1:j + 1]
                    )

                    melhorou = True
                    break

            if melhorou:
                break

    return rota


def perturbar_solucao(rota):
    nova_rota = rota.copy()

    i, j = random.sample(range(len(nova_rota)), 2)

    nova_rota[i], nova_rota[j] = (
        nova_rota[j], nova_rota[i]
    )

    return nova_rota


def atualizar_melhor_solucao(melhor_rota, nova_rota):
    custo_melhor = calcular_custo(melhor_rota)
    custo_novo = calcular_custo(nova_rota)

    if custo_novo < custo_melhor:
        return nova_rota.copy()

    return melhor_rota.copy()


def ILS(cidades, max_iteracoes):
    rota_atual = gerar_solucao_inicial(cidades)

    rota_atual = busca_local_2opt(rota_atual)

    melhor_rota = rota_atual.copy()

    for _ in range(max_iteracoes):
        nova_rota = perturbar_solucao(rota_atual)

        nova_rota = busca_local_2opt(nova_rota)

        melhor_rota = atualizar_melhor_solucao(
            melhor_rota, nova_rota
        )

        rota_atual = nova_rota

    return melhor_rota


def executar_experimentos():
    instancias = {
        "berlin52": 7542,
        "kroA100": 21282,
        "ch150": 6528,
        "kroA200": 29368
    }

    quantidade_execucoes = 10
    max_iteracoes = 200

    for indice_instancia, (nome, otimo) in enumerate(instancias.items()):
        caminho = f"instancias/{nome}.tsp"
        cidades = ler_instancia(caminho)

        resultados = []
        tempos = []

        print("\n===================================")
        print(f"Instância: {nome}")
        print(f"Quantidade de cidades: {len(cidades)}")
        print(f"Iterações por execução: {max_iteracoes}")
        print("===================================")

        for execucao in range(quantidade_execucoes):
            semente = 1000 + indice_instancia * 10 + execucao

            random.seed(semente)

            inicio = time.perf_counter()

            melhor_rota = ILS(cidades, max_iteracoes)

            fim = time.perf_counter()

            custo = calcular_custo(melhor_rota)
            tempo = fim - inicio

            resultados.append(custo)
            tempos.append(tempo)

            print(
                f"Execução {execucao + 1}: "
                f"Semente = {semente} | "
                f"Custo = {custo} | "
                f"Tempo = {tempo:.4f} segundos"
            )

        melhor = min(resultados)
        media = statistics.mean(resultados)
        desvio = statistics.stdev(resultados)
        tempo_medio = statistics.mean(tempos)

        gap = ((melhor - otimo) / otimo) * 100

        print("\n---------- RESULTADOS ----------")
        print(f"Melhor resultado: {melhor}")
        print(f"Média: {media:.2f}")
        print(f"Desvio padrão: {desvio:.2f}")
        print(f"Tempo médio: {tempo_medio:.4f} segundos")
        print(f"Ótimo conhecido: {otimo}")
        print(f"Gap: {gap:.2f}%")
        print("--------------------------------")


def main():
    executar_experimentos()


if __name__ == "__main__":
    main()