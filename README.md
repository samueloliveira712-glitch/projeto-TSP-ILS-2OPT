# Projeto de Algoritmos – Problema do Caixeiro Viajante (TSP)

## 1. Sobre o projeto

Este projeto apresenta a implementação de uma metaheurística para resolver o Problema do Caixeiro Viajante (Traveling Salesman Problem – TSP).

O algoritmo utiliza a metaheurística **Iterated Local Search (ILS)** combinada com o método de busca local **2-opt**, com o objetivo de encontrar rotas de menor custo.

Foram utilizadas quatro instâncias do conjunto TSPLIB: berlin52, kroA100, ch150 e kroA200.

O projeto foi desenvolvido em Python.

## 2. Estrutura do projeto

```text
projeto-tsp/
│
├── README.md
│
├── codigo/
│   └── main.py
│
├── instancias/
│   ├── berlin52.tsp
│   ├── kroA100.tsp
│   ├── ch150.tsp
│   └── kroA200.tsp
│
├── relatorio.md
│
└── apresentacao.pdf
```

## 3. Requisitos

- Python 3.
- Arquivos das instâncias no formato `.tsp`.
- Ambiente capaz de executar programas Python.

O código utiliza apenas bibliotecas nativas do Python:

- `math`
- `random`
- `time`
- `statistics`

Não é necessária a instalação de bibliotecas externas.

## 4. Como executar

Na pasta principal do projeto, execute:

```bash
python codigo/main.py
```

Caso o comando `python` não esteja disponível, utilize:

```bash
python3 codigo/main.py
```

O programa executará os experimentos para as quatro instâncias e apresentará os custos encontrados, tempos de execução e métricas estatísticas.

## 5. Configuração dos experimentos

Foram avaliados três limites máximos de iterações:

- 20 iterações.
- 50 iterações.
- 200 iterações.

Para reproduzir cada configuração, altere a variável `max_iteracoes` dentro da função `executar_experimentos()` no arquivo `codigo/main.py`.

Cada configuração realiza 10 execuções por instância, totalizando 40 execuções.

No conjunto dos três experimentos, foram realizadas 120 execuções.

As sementes aleatórias utilizadas foram:

| Instância | Sementes |
|---|---|
| berlin52 | 1000 a 1009 |
| kroA100 | 1010 a 1019 |
| ch150 | 1020 a 1029 |
| kroA200 | 1030 a 1039 |

Os demais parâmetros foram mantidos constantes durante a comparação.

## 6. Métricas avaliadas

O programa calcula:

- **Best:** melhor custo encontrado nas 10 execuções.
- **Média:** média dos custos das execuções.
- **Desvio padrão:** medida da dispersão dos resultados.
- **Tempo médio:** média dos tempos de execução.
- **Gap:** diferença percentual entre o melhor custo encontrado e o ótimo conhecido.

## 7. Instâncias utilizadas

| Instância | Cidades | Ótimo conhecido |
|---|---:|---:|
| berlin52 | 52 | 7542 |
| kroA100 | 100 | 21282 |
| ch150 | 150 | 6528 |
| kroA200 | 200 | 29368 |

## 8. Resultados

Os resultados completos dos experimentos, incluindo tabelas, análise comparativa e conclusão, estão disponíveis no arquivo `relatorio.md`.

## 9. Ambiente computacional

Os experimentos foram realizados no GitHub Codespaces, utilizando:

- Processador: AMD EPYC 7763 64-Core Processor.
- Processadores disponíveis: 2 vCPUs.
- Memória RAM: 7,8 GiB.
- Arquitetura: x86_64.
- Sistema operacional: Ubuntu Linux (Noble).

## 10. Autor

**Samuel de Oliveira Fidelis da Silva**