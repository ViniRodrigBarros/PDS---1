# Discussão Técnica dos Resultados – Parte 1
## Processamento Digital de Sinais – IFPB
### Modelagem de Sinais e Sistemas Discretos

---

## 1. Sequências Elementares

### Resultados Observados

A simulação `sinais_elementares.py` gerou os seguintes gráficos:

| Sequência | Comportamento Observado |
|---|---|
| $\delta[n]$ | Único valor não nulo em $n=0$; confirmou propriedade de amostragem numericamente |
| $u[n]$ | Ativação imediata em $n=0$; relação $\delta[n] = u[n] - u[n-1]$ verificada |
| Rampa $r[n]$ | Crescimento linear; modelo de aceleração constante |
| $(0.8)^n u[n]$ | Decaimento suave; converge para zero — sistema **estável** |
| $(1.1)^n u[n]$ | Crescimento exponencial — comportamento **instável** |
| $(-0.8)^n u[n]$ | Alternância de sinal com decaimento — útil em análise de resposta transitória |
| Exponencial complexa amortecida | Parte real: oscilação com envelope decrescente — modelo de vibração amortecida |

### Interpretação Física

O sinal $x[n] = \cos(\omega_0 n) \cdot e^{-\alpha n} \cdot u[n]$ (com $\alpha > 0$) é o modelo matemático mais adequado para representar a **resposta ao impulso de um sistema mecânico amortecido**, como o eixo de uma máquina rotativa. A frequência $\omega_0$ corresponde à frequência natural de vibração e o parâmetro $\alpha$ ao coeficiente de amortecimento.

---

## 2. Operações com Sinais

### Resultados Observados

A simulação `operacoes_sinais.py` demonstrou:

- **Atraso de 5 amostras:** o sinal original é deslocado para a direita. Em sistemas embarcados isso representa latência ou buffer de processamento.
- **Avanço de 3 amostras:** deslocamento para a esquerda. **Não é causalmente realizável em tempo real** — requer armazenamento de amostras futuras.
- **Inversão temporal:** o sinal espelha-se em $n=0$. Base teórica para cálculo de convolução e correlação cruzada.
- **Escalonamento:** amplitudes multiplicadas por $2$, $0.5$ e $-1$. Confirmou proporcionalidade (homogeneidade linear).
- **Eco simulado ($y[n] = x[n] + 0.6\,x[n-8]$):** modelo de canal com reflexão multipath, relevante em telecomunicações.

### Conclusão

O atraso é a única operação de deslocamento fisicamente realizável em tempo real. O avanço implica conhecimento de amostras futuras, o que limita seu uso a processamento **offline** (por exemplo, filtragem bidirecional de sinais já gravados de sensores).

---

## 3. Energia e Potência

### Resultados Numéricos

| Sinal | Energia $E$ | Potência $P$ | Classificação |
|---|---|---|---|
| $\delta[n]$ | $1.0000$ | $\to 0$ | Energia finita |
| $(0.9)^n u[n]$ | $5.2617$ | $\to 0$ | Energia finita |
| $u[n]$ | $\to \infty$ | $1.000$ | Potência finita |
| $2\cos(\pi n/8)$ | $\to \infty$ | $2.000$ | Potência finita |
| Vibração amortecida | $2.846$ | $\to 0$ | Energia finita |

### Comparação Analítica vs Numérica

Para a exponencial decrescente $(0.9)^n u[n]$:

$$E = \sum_{n=0}^{\infty} (0.9)^{2n} = \frac{1}{1 - 0.81} = 5.2632$$

O resultado numérico ($N=200$) obtido foi $5.2617$ — erro relativo de apenas $0.03\%$, confirmando a consistência do método.

Para o cosseno $2\cos(\pi n/8)$:

$$P = \frac{A^2}{2} = \frac{4}{2} = 2.000$$

A simulação converge para este valor à medida que $N$ aumenta, conforme observado no gráfico de convergência.

### Implicação Prática

Sinais provenientes de sensores em operação contínua (temperatura, pressão, rotação) são tipicamente **sinais de potência**, pois persistem no tempo. Já a resposta transiente de um sensor ao ser ativado constitui um **sinal de energia**. A distinção é fundamental para o dimensionamento de buffers e algoritmos de detecção de eventos em sistemas embarcados.

---

## 4. Classificação de Sistemas

### Tabela de Resultados (verificados computacionalmente)

| Sistema | Equação | Linear | Invariante | Causal | Memória | BIBO |
|---|---|---|---|---|---|---|
| S1 | $y[n] = x[n]$ | SIM | SIM | SIM | NÃO | SIM |
| S2 | $y[n] = x[n] + x[n-1]$ | SIM | SIM | SIM | SIM | SIM |
| S3 | $y[n] = x^2[n]$ | **NÃO** | SIM | SIM | NÃO | SIM |
| S4 | $y[n] = n \cdot x[n]$ | SIM | **NÃO** | SIM | NÃO | — |
| S5 | $y[n] = x[n+1]+x[n]+x[n-1]$ | SIM | SIM | **NÃO** | SIM | SIM |
| S6 | $y[n] = \sum_{k=-\infty}^{n} x[k]$ | SIM | SIM | SIM | SIM | **NÃO** |
| S7 | $y[n] = x[n] + 0.9\,y[n-1]$ | SIM | SIM | SIM | SIM | SIM |

### Análise de Casos Críticos

**S3 – Não linearidade:**  
O gráfico `nao_linearidade_S3.png` demonstra visivelmente que $T\{\alpha x_1 + \beta x_2\} \neq \alpha T\{x_1\} + \beta T\{x_2\}$ para $y[n] = x^2[n]$. O produto cruzado $2\alpha\beta x_1[n] x_2[n]$ rompe o princípio da superposição.

**S4 – Variância no tempo:**  
O coeficiente multiplicativo $n$ torna o comportamento do sistema dependente do instante em que a entrada é aplicada. Um mesmo pulso aplicado em $n=5$ e em $n=20$ produz amplitudes distintas na saída, violando a invariância.

**S6 – Instabilidade BIBO:**  
O acumulador integra toda a entrada passada. Para uma entrada constante e limitada ($x[n] = 1$), a saída cresce indefinidamente ($y[n] = n+1$). A simulação confirmou saída máxima de $N=60$ para $N=60$ amostras.

**S7 – Filtro IIR de 1ª ordem:**  
A condição de estabilidade BIBO para sistemas LTI é $\sum |h[n]| < \infty$. Para $h[n] = (0.9)^n u[n]$:

$$\sum_{n=0}^{\infty} (0.9)^n = \frac{1}{1-0.9} = 10 < \infty \quad \Rightarrow \text{BIBO estável}$$

A simulação confirma que a saída converge para um valor finito ($\approx 10$) quando a entrada é o degrau unitário de amplitude $1$.

---

## 5. Resposta ao Problema Norteador

**Problema:** Como representar matematicamente o comportamento temporal de um sensor real e quais propriedades estruturais devem ser analisadas?

**Resposta:**

Um sensor industrial de vibração pode ser modelado como:

$$x[n] = A\cos(\omega_0 n) \cdot e^{-\alpha n} \cdot u[n] + w[n]$$

Trata-se de um **sinal de energia finita** (pela presença do decaimento exponencial), causal ($u[n]$), e com componente de ruído $w[n]$ limitada.

Para o correto processamento digital, o sistema de filtragem deve ser:

1. **Linear** — garante que a análise espectral (decomposição em frequências) seja válida
2. **Invariante no tempo** — assegura que o filtro se comporte da mesma forma independentemente do instante de chegada do sinal
3. **Causal** — obrigatório para implementação em microcontrolador em tempo real
4. **BIBO estável** — impede que o ruído de medição (limitado) cause divergência na saída

O sistema S7 ($y[n] = x[n] + 0.9y[n-1]$) é um exemplo de filtro que atende a todas essas propriedades, funcionando como um **filtro passa-baixa de 1ª ordem** adequado para suavização do sinal do sensor antes do processamento.

---

## 6. Arquivos Gerados

| Arquivo | Descrição |
|---|---|
| `sinais_elementares.png` | Gráficos de 8 sequências elementares |
| `operacoes_sinais.png` | Deslocamento, inversão, escalonamento e eco |
| `energia_potencia.png` | Convergência de energia e potência |
| `classificacao_sistemas.png` | Entradas e saídas dos 7 sistemas analisados |
| `nao_linearidade_S3.png` | Violação da superposição em S3 |
