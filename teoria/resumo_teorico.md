# Resumo Teórico – Parte 1
## Modelagem de Sinais e Sistemas Discretos

**Disciplina:** Processamento Digital de Sinais – IFPB  
**Referências:** Oppenheim & Schafer (2010); Proakis & Manolakis (2006); Lathi (2007)

---

## 1. Sinais Contínuos e Discretos

### 1.1 Sinal Contínuo no Tempo

Um **sinal contínuo** $x(t)$ é definido para todo valor real de $t \in \mathbb{R}$. Representa fenômenos físicos como temperatura, pressão, tensão elétrica e vibração mecânica em sua forma natural.

$$x : \mathbb{R} \rightarrow \mathbb{R} \quad \text{(ou } \mathbb{C} \text{)}$$

**Exemplo:** sinal de vibração de um eixo rotativo medido por um acelerômetro analógico.

### 1.2 Sinal Discreto no Tempo

Um **sinal discreto** $x[n]$ é definido apenas para valores inteiros de $n \in \mathbb{Z}$, sendo obtido tipicamente pelo processo de **amostragem** de um sinal contínuo:

$$x[n] = x_a(nT_s), \quad n \in \mathbb{Z}$$

onde $T_s = 1/f_s$ é o período de amostragem e $f_s$ é a frequência de amostragem.

Conforme Oppenheim e Schafer, sinais discretos são representados como **sequências numéricas** e constituem a forma fundamental de entrada/saída em sistemas de processamento digital.

**Interpretação física:** um sensor industrial de temperatura que envia leituras a cada 10 ms produz uma sequência discreta $x[n]$, em que cada amostra $x[n]$ representa a temperatura medida no instante $t = nT_s$.

---

## 2. Sequências Elementares

### 2.1 Impulso Unitário (Delta de Kronecker)

$$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \neq 0 \end{cases}$$

**Propriedade de seleção:**

$$x[n] \cdot \delta[n - k] = x[k] \cdot \delta[n - k]$$

**Propriedade de amostragem:**

$$\sum_{n=-\infty}^{+\infty} x[n] \cdot \delta[n - k] = x[k]$$

O impulso unitário é a sequência mais fundamental do processamento digital: qualquer sinal discreto pode ser expresso como combinação linear de impulsos deslocados.

$$x[n] = \sum_{k=-\infty}^{+\infty} x[k] \cdot \delta[n - k]$$

### 2.2 Degrau Unitário

$$u[n] = \begin{cases} 1, & n \geq 0 \\ 0, & n < 0 \end{cases}$$

**Relação com o impulso:**

$$u[n] = \sum_{k=-\infty}^{n} \delta[k] \qquad \Leftrightarrow \qquad \delta[n] = u[n] - u[n-1]$$

**Interpretação física:** modela o momento de ativação de um sistema, como o acionamento de um sensor ou o início de uma transmissão de dados.

### 2.3 Exponencial Real

$$x[n] = A \cdot a^n \cdot u[n], \quad a, A \in \mathbb{R}$$

| Condição | Comportamento |
|---|---|
| $\|a\| < 1$ | Sequência decrescente (estável) |
| $\|a\| > 1$ | Sequência crescente (instável) |
| $a < 0$ | Alternância de sinal |
| $a = 1$ | Constante |

### 2.4 Exponencial Complexa

$$x[n] = A \cdot e^{(σ + j\omega_0)n} = A \cdot e^{σn} \cdot e^{j\omega_0 n}$$

Pela fórmula de Euler:

$$e^{j\omega_0 n} = \cos(\omega_0 n) + j\sin(\omega_0 n)$$

A componente $\omega_0$ é a **frequência digital** (rad/amostra), com período $N$ inteiro satisfazendo:

$$\omega_0 N = 2\pi k, \quad k \in \mathbb{Z}$$

**Relação com sinais cossenoidais:**

$$x[n] = A \cos(\omega_0 n + \phi) = \text{Re}\left\{A e^{j(\omega_0 n + \phi)}\right\}$$

**Aplicação:** sinais de vibração mecânica periódica, portadoras em sistemas de comunicação digital, análise modal de estruturas.

### 2.5 Sequência Rampa

$$r[n] = n \cdot u[n] = \begin{cases} n, & n \geq 0 \\ 0, & n < 0 \end{cases}$$

---

## 3. Operações com Sinais Discretos

### 3.1 Deslocamento Temporal

$$y[n] = x[n - n_0]$$

- $n_0 > 0$: **atraso** (deslocamento para a direita)  
- $n_0 < 0$: **avanço** (deslocamento para a esquerda)

Em sistemas causais, apenas atrasos são fisicamente realizáveis.

### 3.2 Inversão Temporal (Reflexão)

$$y[n] = x[-n]$$

Espelha a sequência em torno de $n = 0$. Utilizada na definição de convolução e correlação.

### 3.3 Escalonamento de Amplitude

$$y[n] = \alpha \cdot x[n], \quad \alpha \in \mathbb{R}$$

### 3.4 Soma e Produto de Sequências

$$y[n] = x_1[n] + x_2[n] \qquad \text{(soma ponto a ponto)}$$
$$y[n] = x_1[n] \cdot x_2[n] \qquad \text{(produto ponto a ponto)}$$

### 3.5 Subamostragem e Interpolação

**Subamostragem** (decimação) por fator $M$:

$$y[n] = x[Mn]$$

**Interpolação** por fator $L$:

$$y[n] = \begin{cases} x[n/L], & n = kL, \; k \in \mathbb{Z} \\ 0, & \text{caso contrário} \end{cases}$$

---

## 4. Energia e Potência de Sinais Discretos

### 4.1 Energia

A **energia total** de um sinal discreto é definida como:

$$E = \sum_{n=-\infty}^{+\infty} |x[n]|^2$$

- Se $0 < E < \infty$: sinal de **energia finita**
- Se $E = \infty$: sinal de **energia infinita**

### 4.2 Potência Média

A **potência média** de um sinal é:

$$P = \lim_{N \to \infty} \frac{1}{2N+1} \sum_{n=-N}^{N} |x[n]|^2$$

- Se $0 < P < \infty$: sinal de **potência finita**
- Sinais periódicos possuem potência finita não nula

### 4.3 Classificação Energética

| Tipo de Sinal | Energia $E$ | Potência $P$ |
|---|---|---|
| Sinal de energia | $0 < E < \infty$ | $P = 0$ |
| Sinal de potência | $E = \infty$ | $0 < P < \infty$ |
| Nenhum dos dois | $E = \infty$ | $P = \infty$ |

**Exemplo:** o impulso unitário $\delta[n]$ tem energia $E = 1$ (sinal de energia). O degrau unitário $u[n]$ tem energia infinita e potência $P = 1/2$ (sinal de potência).

---

## 5. Classificação de Sistemas Discretos

Um sistema discreto é um operador $\mathcal{T}\{\cdot\}$ que mapeia uma sequência de entrada $x[n]$ em uma sequência de saída $y[n]$:

$$y[n] = \mathcal{T}\{x[n]\}$$

### 5.1 Sistemas com e sem Memória

**Sem memória (ou instantâneo):** a saída $y[n]$ depende exclusivamente da entrada no mesmo instante $n$.

$$y[n] = (x[n])^2 \quad \Rightarrow \text{sem memória}$$

**Com memória:** a saída depende de amostras passadas (ou futuras) da entrada.

$$y[n] = \frac{1}{3}(x[n] + x[n-1] + x[n-2]) \quad \Rightarrow \text{com memória}$$

**Aplicação prática:** filtros de média móvel (com memória) são utilizados para suavização de sinais de sensores industriais.

### 5.2 Linearidade

Um sistema é **linear** se satisfaz simultaneamente:

- **Aditividade:** $\mathcal{T}\{x_1[n] + x_2[n]\} = \mathcal{T}\{x_1[n]\} + \mathcal{T}\{x_2[n]\}$
- **Homogeneidade:** $\mathcal{T}\{\alpha x[n]\} = \alpha \cdot \mathcal{T}\{x[n]\}$

De forma compacta (princípio da superposição):

$$\mathcal{T}\{\alpha x_1[n] + \beta x_2[n]\} = \alpha \mathcal{T}\{x_1[n]\} + \beta \mathcal{T}\{x_2[n]\}$$

**Exemplo linear:** $y[n] = 3x[n] - 2x[n-1]$

**Exemplo não linear:** $y[n] = x^2[n] + 1$ (o termo constante viola a homogeneidade para entrada nula)

### 5.3 Invariância no Tempo

Um sistema é **invariante no tempo (LTI)** se um deslocamento na entrada produz o mesmo deslocamento na saída:

$$x[n] \rightarrow y[n] \implies x[n - n_0] \rightarrow y[n - n_0], \quad \forall n_0$$

**Exemplo invariante:** $y[n] = x[n] + x[n-1]$

**Exemplo variante:** $y[n] = n \cdot x[n]$ (o coeficiente $n$ altera o comportamento conforme o instante)

### 5.4 Causalidade

Um sistema é **causal** se a saída $y[n]$ depende apenas da entrada no instante presente e em instantes passados ($n' \leq n$). Não utiliza amostras futuras.

$$y[n] = \sum_{k=0}^{\infty} h[k] \cdot x[n-k] \quad \Rightarrow \text{causal }(h[k] = 0 \text{ para } k < 0)$$

Conforme Lathi, sistemas causais são os únicos implementáveis em tempo real, pois não requerem conhecimento de amostras futuras.

**Exemplo causal:** $y[n] = x[n] + 0.5 x[n-1]$

**Exemplo não causal:** $y[n] = x[n+1] + x[n] + x[n-1]$ (filtro centrado – utilizado em processamento offline)

### 5.5 Estabilidade BIBO

Um sistema é **BIBO estável** (*Bounded-Input Bounded-Output*) se para toda entrada limitada a saída também é limitada:

$$|x[n]| \leq M_x < \infty \implies |y[n]| \leq M_y < \infty$$

**Condição necessária e suficiente para sistemas LTI:**

$$\sum_{n=-\infty}^{+\infty} |h[n]| < \infty$$

A resposta ao impulso $h[n]$ deve ser absolutamente somável.

**Exemplo estável:** $h[n] = (0.5)^n u[n]$ — série geométrica convergente.

**Exemplo instável:** $h[n] = (2)^n u[n]$ — série geométrica divergente.

**Importância prática:** a falta de estabilidade em um sistema embarcado de controle pode causar saturação dos atuadores ou oscilações descontroladas.

### 5.6 Invertibilidade

Um sistema é **invertível** se existe um sistema inverso $\mathcal{T}^{-1}\{\cdot\}$ tal que:

$$\mathcal{T}^{-1}\{\mathcal{T}\{x[n]\}\} = x[n]$$

**Exemplo invertível:** $y[n] = 2x[n]$ — sistema inverso: $x[n] = y[n]/2$

**Exemplo não invertível:** $y[n] = x^2[n]$ — a saída perde a informação de sinal, impossibilitando a recuperação única de $x[n]$.

**Aplicação:** em telecomunicações, canais de comunicação devem ser invertíveis para que o receptor possa recuperar o sinal transmitido (equalizadores de canal).

---

## 6. Síntese: Tabela de Classificação de Sistemas

| Propriedade | Condição | Exemplo |
|---|---|---|
| Sem memória | $y[n]$ depende só de $x[n]$ | $y[n] = x^2[n]$ |
| Com memória | $y[n]$ depende de $x[n-k]$, $k \neq 0$ | $y[n] = x[n] + x[n-1]$ |
| Linear | Superposição válida | $y[n] = ax[n] + bx[n-1]$ |
| Não linear | Superposição inválida | $y[n] = x^2[n]$ |
| Causal | $y[n]$ depende só de $x[n'], n' \leq n$ | $y[n] = x[n] - x[n-2]$ |
| Não causal | $y[n]$ depende de $x[n'], n' > n$ | $y[n] = x[n+1]$ |
| Invariante | Deslocamento preservado | $y[n] = x[n-1]$ |
| Variante | Coeficiente depende de $n$ | $y[n] = n \cdot x[n]$ |
| BIBO estável | $\sum\|h[n]\| < \infty$ | $h[n] = (0.9)^n u[n]$ |
| BIBO instável | $\sum\|h[n]\| = \infty$ | $h[n] = (1.1)^n u[n]$ |

---

## 7. Aplicação ao Problema Norteador

Considerando um **sensor industrial de vibração** (acelerômetro), o sinal adquirido pode ser modelado como:

$$x[n] = A \cos(\omega_0 n) \cdot e^{-\alpha n} \cdot u[n] + w[n]$$

onde:
- $A \cos(\omega_0 n)$ — componente oscilatória da vibração mecânica
- $e^{-\alpha n}$ — amortecimento exponencial ($\alpha > 0$: estável)
- $u[n]$ — indica que o sinal começa em $n = 0$ (ativação do sensor)
- $w[n]$ — ruído de medição (modelado como sequência aleatória limitada)

Para o **correto processamento digital** desse sinal, o sistema de processamento deve possuir:

1. **Linearidade** — para que a superposição permita separar componentes espectrais
2. **Causalidade** — para operação em tempo real no sistema embarcado
3. **Estabilidade BIBO** — para que o ruído $w[n]$ limitado não cause saída ilimitada
4. **Invariância no tempo** — para que o comportamento do filtro não mude com o tempo

---

## 8. Referências

- OPPENHEIM, A. V.; SCHAFER, R. W. *Discrete-Time Signal Processing*. 3. ed. Prentice Hall, 2010. Cap. 1 e 2.
- PROAKIS, J. G.; MANOLAKIS, D. G. *Digital Signal Processing*. 4. ed. Prentice Hall, 2006. Cap. 1 e 2.
- LATHI, B. P. *Sinais e Sistemas Lineares*. 2. ed. Bookman, 2007. Cap. 5 e 6.
