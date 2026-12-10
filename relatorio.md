# RELATÓRIO – PROJETO DE ALGORITMOS
## Problema do Caixeiro Viajante (TSP) utilizando ILS

**Aluno:** Samuel de Oliveira Fidelis da Silva

## 1. Introdução

O Problema do Caixeiro Viajante (Traveling Salesman Problem – TSP) consiste em encontrar a menor rota possível que permita visitar um conjunto de cidades uma única vez, retornando à cidade inicial.

O problema possui grande importância na área de otimização combinatória, sendo aplicado em situações como planejamento de rotas, logística e transporte.

Neste trabalho, foi implementada uma metaheurística baseada em *Iterated Local Search* (ILS), utilizando o método 2-opt para melhorar as soluções encontradas. O objetivo é avaliar o desempenho do algoritmo em diferentes instâncias do problema.

## 2. Definição do problema

O objetivo do TSP é determinar uma rota de menor custo que passe por todas as cidades exatamente uma vez e retorne à cidade de origem.

As instâncias utilizadas neste trabalho possuem coordenadas bidimensionais e utilizam a métrica EUC_2D.

Foram utilizadas quatro instâncias:

| Instância | Número de cidades | Ótimo conhecido |
|---|---:|---:|
| berlin52 | 52 | 7542 |
| kroA100 | 100 | 21282 |
| ch150 | 150 | 6528 |
| kroA200 | 200 | 29368 |

## 3. Fundamentação matemática

### 3.1 Distância entre cidades

A distância entre duas cidades é calculada pela distância euclidiana:

$$
d(i,j)=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}
$$

Em que:

- $$d(i,j)$$: distância euclidiana entre as cidades (i) e (j).

- $$i$$: identificação da primeira cidade.

- $$j$$: identificação da segunda cidade.

- $$x_i$$: coordenada horizontal da cidade (i).

- $$x_j$$: coordenada horizontal da cidade (j).

- $$y_i$$: coordenada vertical da cidade (i).

- $$y_j$$: coordenada vertical da cidade (j).

Como as instâncias utilizam a métrica EUC_2D, a distância é arredondada para o inteiro mais próximo.

### 3.2 Custo total da rota

O custo de uma rota corresponde à soma das distâncias entre cidades consecutivas, incluindo o retorno da última cidade à primeira:

$$
C(R)=\sum_{i=1}^{n}d(r_i,r_{i+1})
$$

- $$(C(R))$$: custo total da rota.

- $$(R)$$: rota percorrida.

- $$(n)$$: número total de cidades.

- $$(i)$$: índice que identifica a posição da cidade na sequência da rota.

- $$(r_i)$$: cidade que ocupa a posição atual (i).

- $$(r_{i+1})$$: cidade seguinte na sequência.

- $$(d(r_i,r_{i+1}))$$: distância entre a cidade atual e a próxima.

Nessa expressão, considera-se que $$\(r_{n+1}=r_1\)$$, representando o retorno da última cidade à cidade inicial e completando o ciclo da rota.

### 3.3 Função objetivo

O objetivo do algoritmo é minimizar o custo total da rota:

$$
\min C(R)
$$

Em que:

- $$\min$$: representa a operação de minimização, ou seja, busca pelo menor valor possível.

- $$C(R)$$: custo total da rota.

- $$R$$: representa uma rota que visita todas as cidades e retorna à cidade inicial.

### 3.4 Movimento 2-opt

O método 2-opt procura melhorar uma rota substituindo duas arestas por outras duas, invertendo a sequência de cidades entre elas.

A variação do custo é calculada por:

$$
\Delta=d(a,c)+d(b,d)-d(a,b)-d(c,d)
$$

Em que:

- $$\Delta$$: variação do custo da rota após a troca das arestas.

- $$a$$: primeira cidade da primeira aresta removida.

- $$b$$: segunda cidade da primeira aresta removida.

- $$c$$: primeira cidade da segunda aresta removida.

- $$d$$: segunda cidade da segunda aresta removida.

- $$d(a,c)$$: distância da nova aresta entre as cidades (a) e (c).

- $$d(b,d)$$: distância da nova aresta entre as cidades (b) e (d).

- $$d(a,b)$$: distância da primeira aresta removida.

- $$d(c,d)$$: distância da segunda aresta removida.

Quando $$\Delta<0$$, o movimento representa uma redução no custo da rota, sendo considerado uma melhoria.

### 3.5 Métricas de avaliação

Para avaliar o desempenho do algoritmo, foram utilizadas cinco métricas: melhor solução, média dos custos, desvio padrão, tempo médio de execução e gap em relação à solução ótima conhecida.

**Melhor solução (Best):**

$$
Best = \min(x_1,x_2,\ldots,x_n)
$$

Onde:
- $Best$ representa o menor custo encontrado entre as execuções.
- $x_i$ representa o custo obtido na execução de número $i$.
- $n$ representa a quantidade total de execuções.
- $\min$ indica que será escolhido o menor valor entre os custos.

**Média dos custos (Mean):**

$$
\bar{x} = \frac{\sum_{i=1}^{n}x_i}{n}
$$

Onde:
- $\bar{x}$ representa a média dos custos obtidos.
- $\sum$ indica a soma dos valores.
- $x_i$ representa o custo da execução de número $i$.
- $i$ é o índice que identifica cada execução, começando em 1.
- $n$ representa a quantidade total de execuções.

**Desvio padrão (Standard Deviation):**

$$
s = \sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}
$$

Onde:
- $s$ representa o desvio padrão amostral.
- $x_i$ representa o custo da execução de número $i$.
- $\bar{x}$ representa a média dos custos.
- $n$ representa a quantidade total de execuções.
- $i$ identifica cada execução, de 1 até $n$.
- $\sqrt{\ }$ representa a raiz quadrada.
- $n-1$ representa o número de graus de liberdade utilizado no cálculo do desvio padrão amostral.

**Tempo médio de execução:**

$$
T_{médio} = \frac{\sum_{i=1}^{n}t_i}{n}
$$

Onde:
- $T_{médio}$ representa o tempo médio de execução, em segundos.
- $t_i$ representa o tempo gasto na execução de número $i$.
- $n$ representa a quantidade total de execuções.
- $i$ identifica cada execução, de 1 até $n$.

**Gap em relação à solução ótima:**

$$
Gap(\%) = \frac{Best-Ótimo}{Ótimo}\times 100
$$

Onde:
- $Gap(\%)$ representa a diferença percentual entre a melhor solução encontrada e a solução ótima conhecida.
- $Best$ representa o menor custo encontrado pelo algoritmo.
- $Ótimo$ representa o custo da solução ótima conhecida para a instância.
- $100$ é o fator utilizado para expressar o resultado em porcentagem.

Quanto menor o gap, mais próxima a solução encontrada está da solução ótima conhecida.
## 4. Descrição da metaheurística

O algoritmo implementado utiliza a metaheurística *Iterated Local Search* (ILS), combinada com a busca local 2-opt.

O funcionamento ocorre por meio das seguintes etapas:

1. Geração de uma solução inicial aleatória.
2. Aplicação da busca local 2-opt para melhorar a rota.
3. Perturbação da solução por meio da troca de duas cidades escolhidas aleatoriamente.
4. Aplicação novamente da busca local 2-opt.
5. Atualização da melhor solução encontrada, caso a nova solução seja melhor.
6. Repetição do processo até atingir o limite de iterações definido.

O algoritmo mantém separadamente a melhor solução encontrada durante toda a execução. A solução atual continua sendo explorada mesmo quando uma nova rota apresenta custo superior ao melhor resultado registrado.

### 4.1 Representação da solução

Cada cidade é representada por suas coordenadas (x, y). A solução é armazenada como uma lista ordenada de cidades, na qual a posição de cada cidade determina sua sequência na rota.

### 4.2 Solução inicial

A solução inicial é gerada aleatoriamente por meio do embaralhamento da lista de cidades.

### 4.3 Busca local

A busca local utiliza a estratégia de primeiro movimento de melhoria (*First Improvement*). O algoritmo percorre as possíveis trocas de arestas e, ao encontrar uma alteração que reduz o custo da rota, aplica o movimento imediatamente e reinicia a busca. O processo termina quando nenhuma troca disponível consegue melhorar a solução.

### 4.4 Perturbação

A perturbação consiste na escolha aleatória de duas cidades da rota e na troca de suas posições.

Essa operação permite explorar novas regiões do espaço de soluções e evita que o algoritmo permaneça restrito a uma única solução local.

### 4.5 Critério de parada

O critério de parada principal é um número máximo de iterações da metaheurística ILS.

Foram avaliadas três configurações:

- 20 iterações.
- 50 iterações.
- 200 iterações.

A busca local 2-opt também possui seu próprio critério de parada: ela termina quando não encontra mais movimentos que reduzam o custo da rota.

A escolha dessas três configurações teve como finalidade avaliar a influência do número de iterações sobre a qualidade das soluções e o custo computacional. Dessa forma, foi possível comparar o ganho obtido com o aumento do esforço de busca e o consequente crescimento do tempo de execução.

## 5. Implementação

O algoritmo foi desenvolvido em Python, utilizando bibliotecas nativas da linguagem.

As principais funções implementadas são:

- `calcular_distancia`: calcula a distância entre duas cidades.
- `calcular_custo`: calcula o custo total de uma rota.
- `busca_local_2opt`: realiza a melhoria da solução por meio do método 2-opt.
- `perturbar_solucao`: realiza a troca aleatória de duas cidades.
- `ILS`: executa a metaheurística Iterated Local Search.
- `executar_experimentos`: realiza as execuções e calcula as métricas estatísticas.

A implementação foi organizada da seguinte forma:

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

## 6. Metodologia experimental

Foram realizados experimentos utilizando as quatro instâncias selecionadas.

Para cada instância, foram executadas 10 repetições independentes, utilizando sementes aleatórias fixas e diferentes.

As sementes foram organizadas da seguinte maneira:

- berlin52: 1000 a 1009.
- kroA100: 1010 a 1019.
- ch150: 1020 a 1029.
- kroA200: 1030 a 1039.

Foram avaliadas três configurações:

- Experimento 1: 20 iterações.
- Experimento 2: 50 iterações.
- Experimento 3: 200 iterações.

Em todas as configurações, foram mantidos os mesmos parâmetros, alterando apenas o limite máximo de iterações.

Cada configuração totalizou 40 execuções, sendo 10 para cada instância. Portanto, foram realizadas 120 execuções no conjunto dos três experimentos.

As métricas registradas foram:

- Melhor custo encontrado.
- Média dos custos.
- Desvio padrão.
- Tempo médio de execução.
- Gap percentual em relação ao ótimo conhecido.

## 7. Ambiente computacional

Os experimentos foram realizados no ambiente GitHub Codespaces, utilizando a configuração padrão disponibilizada pela plataforma.

As características do ambiente foram:

| Característica | Especificação |
|---|---|
| Processador | AMD EPYC 7763 64-Core Processor |
| Processadores disponíveis | 2 vCPUs |
| Memória RAM | 7,8 GiB |
| Arquitetura | x86_64 |
| Sistema operacional | Ubuntu Linux (Noble) |
| Linguagem | Python |

## 8. Resultados experimentais

### 8.1 Resultados com 20 iterações

Foram realizadas 10 execuções para cada instância.

| Instância | Best | Média | Desvio padrão | Tempo médio (s) | Gap (%) |
|---|---:|---:|---:|---:|---:|
| berlin52 | 7604 | 7842,60 | 158,07 | 0,3464 | 0,82 |
| kroA100 | 21602 | 21865,60 | 234,06 | 2,3142 | 1,50 |
| ch150 | 6768 | 6879,10 | 63,14 | 6,7915 | 3,68 |
| kroA200 | 30328 | 30985,10 | 380,50 | 17,1453 | 3,27 |

Com 20 iterações, o algoritmo apresentou resultados próximos aos valores ótimos conhecidos, especialmente nas instâncias menores.

A instância berlin52 apresentou o menor gap, enquanto ch150 apresentou a maior diferença percentual em relação ao ótimo conhecido.

O tempo médio de execução aumentou conforme o número de cidades das instâncias.

### 8.2 Resultados com 50 iterações

Na segunda configuração, o limite máximo foi aumentado para 50 iterações, mantendo os demais parâmetros.

| Instância | Best | Média | Desvio padrão | Tempo médio (s) | Gap (%) |
|---|---:|---:|---:|---:|---:|
| berlin52 | 7542 | 7797,30 | 153,64 | 0,6813 | 0,00 |
| kroA100 | 21529 | 21737,20 | 200,69 | 4,4536 | 1,16 |
| ch150 | 6689 | 6816,20 | 87,76 | 12,8944 | 2,47 |
| kroA200 | 30083 | 30535,80 | 366,36 | 31,3937 | 2,43 |

Com 50 iterações, houve melhoria no melhor custo encontrado e na média dos custos em todas as instâncias.

A instância berlin52 alcançou o valor ótimo conhecido de 7542, resultando em gap de 0%.

As demais instâncias também apresentaram redução no gap em comparação com o experimento de 20 iterações.

Entretanto, o aumento do número de iterações também elevou o tempo médio de execução.

### 8.3 Resultados com 200 iterações

Na terceira configuração, o limite máximo foi aumentado para 200 iterações, mantendo os demais parâmetros.

| Instância | Best | Média | Desvio padrão | Tempo médio (s) | Gap (%) |
|---|---:|---:|---:|---:|---:|
| berlin52 | 7542 | 7618,70 | 81,71 | 2,3350 | 0,00 |
| kroA100 | 21343 | 21481,60 | 122,56 | 13,6110 | 0,29 |
| ch150 | 6620 | 6697,10 | 35,47 | 38,4331 | 1,41 |
| kroA200 | 29978 | 30127,30 | 123,85 | 101,1344 | 2,08 |

Com 200 iterações, o algoritmo apresentou os melhores resultados médios entre as três configurações em todas as instâncias.

A instância berlin52 manteve o valor ótimo conhecido de 7542, com gap de 0%.

A instância kroA100 apresentou gap de apenas 0,29%, enquanto ch150 e kroA200 apresentaram gaps de 1,41% e 2,08%, respectivamente.

O aumento do número de iterações também elevou o tempo médio de execução, principalmente nas instâncias maiores.

### 8.4 Comparação entre as configurações

A tabela abaixo apresenta a evolução do gap percentual conforme o aumento do número de iterações.

| Instância | Gap (20) | Gap (50) | Gap (200) |
|---|---:|---:|---:|
| berlin52 | 0,82% | 0,00% | 0,00% |
| kroA100 | 1,50% | 1,16% | 0,29% |
| ch150 | 3,68% | 2,47% | 1,41% |
| kroA200 | 3,27% | 2,43% | 2,08% |

Também foi observada a evolução do tempo médio de execução:

| Instância | Tempo (20) | Tempo (50) | Tempo (200) |
|---|---:|---:|---:|
| berlin52 | 0,3464 s | 0,6813 s | 2,3350 s |
| kroA100 | 2,3142 s | 4,4536 s | 13,6110 s |
| ch150 | 6,7915 s | 12,8944 s | 38,4331 s |
| kroA200 | 17,1453 s | 31,3937 s | 101,1344 s |

A comparação demonstra que o aumento do número de iterações contribuiu para melhorar a qualidade das soluções encontradas.

Na instância berlin52, o melhor resultado já havia alcançado o ótimo conhecido com 50 iterações, permanecendo igual na configuração de 200 iterações.

Nas outras três instâncias, o melhor custo encontrado continuou diminuindo conforme o aumento do limite de iterações.

Por outro lado, os tempos médios de execução também aumentaram, demonstrando o custo computacional associado à ampliação da busca.

## 9. Análise dos resultados

Os resultados demonstram que a metaheurística ILS combinada com 2-opt conseguiu encontrar soluções próximas aos valores ótimos conhecidos nas quatro instâncias avaliadas.

A comparação entre as três configurações mostrou que o aumento do número de iterações favoreceu a qualidade das soluções.

Com 200 iterações, foram obtidos os menores gaps nas instâncias kroA100, ch150 e kroA200. A instância berlin52 alcançou o ótimo conhecido já na configuração de 50 iterações.

A instância kroA100 apresentou gap de apenas 0,29% com 200 iterações, demonstrando uma solução bastante próxima do ótimo conhecido.

As instâncias maiores apresentaram maior tempo de execução, principalmente kroA200, que passou de aproximadamente 17 segundos com 20 iterações para aproximadamente 101 segundos com 200 iterações.

Também foi possível observar que o aumento das iterações não garante que todas as execuções encontrem o ótimo global, pois o algoritmo depende das soluções iniciais aleatórias e dos movimentos utilizados durante a busca.

Uma limitação da implementação é a utilização de uma perturbação simples, baseada na troca de duas cidades. Outros operadores de perturbação ou estratégias de aceitação poderiam ser investigados em trabalhos futuros.

De modo geral, a configuração de 200 iterações apresentou a melhor qualidade de solução entre as configurações testadas, embora tenha exigido maior tempo computacional.

## 10. Conclusão

O trabalho teve como objetivo implementar e avaliar uma metaheurística para resolver o Problema do Caixeiro Viajante.

A implementação da metaheurística Iterated Local Search, combinada com o método 2-opt, permitiu obter soluções competitivas para as quatro instâncias avaliadas.

A comparação entre 20, 50 e 200 iterações demonstrou que o aumento do limite de iterações melhorou os resultados encontrados, embora também tenha aumentado o tempo de execução.

A instância berlin52 alcançou o valor ótimo conhecido nas configurações de 50 e 200 iterações. As demais instâncias também apresentaram resultados próximos aos valores de referência, com destaque para kroA100, que atingiu gap de 0,29% na configuração de 200 iterações.

Conclui-se que a abordagem implementada foi capaz de produzir boas soluções para o problema, demonstrando a aplicação de técnicas de busca local e metaheurísticas em problemas de otimização combinatória.
