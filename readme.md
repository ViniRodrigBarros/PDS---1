# Estudo Dirigido – Parte 1
## Processamento Digital de Sinais – IFPB
### Modelagem de Sinais e Sistemas Discretos

**Curso:** Engenharia da Computação / Telemática  
**Disciplina:** Processamento Digital de Sinais  
**Data de Entrega:** 31/03/2026

---

## Problema Norteador (PBL)

> Como representar matematicamente o comportamento temporal de um sensor real e quais propriedades estruturais devem ser analisadas para garantir o correto processamento digital desse sinal?

---

## Estrutura do Repositório

```
PDS - 1/
├── README.md                          ← este arquivo
├── teoria/
│   └── resumo_teorico.md              ← resumo teórico fundamentado
├── simulacoes/
│   ├── sinais_elementares.py          ← impulso, degrau, exponenciais
│   ├── operacoes_sinais.py            ← deslocamento, inversão, escalonamento
│   ├── energia_potencia.py            ← cálculo de energia e potência
│   └── classificacao_sistemas.py      ← exemplos de classificação de sistemas
└── resultados/
    └── discussao.md                   ← análise e discussão dos resultados
```

---

## Conteúdos Abordados

- Definição de sinais contínuos e discretos
- Sequências elementares: impulso unitário, degrau unitário, exponenciais complexas
- Operações com sinais: deslocamento temporal, inversão, escalonamento de amplitude
- Energia e potência de sinais discretos
- Classificação de sistemas discretos:
  - Sistemas com e sem memória
  - Sistemas lineares e não lineares
  - Sistemas causais e não causais
  - Sistemas invariantes e variantes no tempo
  - Estabilidade BIBO (Bounded-Input Bounded-Output)
  - Invertibilidade

---

## Requisitos para Execução das Simulações

- Python 3.8+
- NumPy
- Matplotlib

Instalação das dependências:

```bash
pip install numpy matplotlib
```

Execução de uma simulação:

```bash
python simulacoes/sinais_elementares.py
```

---

## Referências Bibliográficas

- OPPENHEIM, A. V.; SCHAFER, R. W. *Discrete-Time Signal Processing*. 3. ed. Prentice Hall, 2010.
- PROAKIS, J. G.; MANOLAKIS, D. G. *Digital Signal Processing: Principles, Algorithms, and Applications*. 4. ed. Prentice Hall, 2006.
- LATHI, B. P. *Sinais e Sistemas Lineares*. 2. ed. Bookman, 2007.
