"""
Simulação 4 – Classificação de Sistemas Discretos
===================================================
Processamento Digital de Sinais – IFPB
Parte 1: Modelagem de Sinais e Sistemas Discretos

Sistemas analisados e suas propriedades:
  S1: y[n] = x[n]                            → linear, invariante, causal, sem memória, BIBO estável
  S2: y[n] = x[n] + x[n-1]                   → linear, invariante, causal, com memória, BIBO estável
  S3: y[n] = x²[n]                            → NÃO linear, invariante, causal, sem memória, BIBO estável
  S4: y[n] = n·x[n]                           → linear, NÃO invariante, causal, sem memória
  S5: y[n] = x[n+1] + x[n] + x[n-1]          → linear, invariante, NÃO causal, com memória, BIBO estável
  S6: acumulador y[n] = Σ x[k] (k=-∞..n)     → linear, invariante, causal, com memória, NÃO BIBO estável
  S7: y[n] = (0.9)^n * u[n] (filtro IIR)     → linear, invariante, causal, com memória, BIBO estável

Referências:
  Oppenheim & Schafer, Discrete-Time Signal Processing, Seção 2.3–2.8
  Lathi, Sinais e Sistemas Lineares, Cap. 5
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec


# ─── Entradas de teste ──────────────────────────────────────────────────────

N = 60
n = np.arange(0, N)

# Entrada principal: pulso retangular (bounded)
x1 = np.zeros(N)
x1[5:20] = 1.0

# Segunda entrada para teste de linearidade
x2 = np.zeros(N)
x2[10:25] = 0.5

# Constantes para superposição
alpha, beta = 2.0, 3.0


# ─── Implementação dos sistemas ─────────────────────────────────────────────

def S1(x):
    """S1: y[n] = x[n]  — identidade."""
    return x.copy()


def S2(x):
    """S2: y[n] = x[n] + x[n-1]  — diferenciador de 1ª ordem."""
    y = np.zeros_like(x)
    for i in range(len(x)):
        y[i] = x[i] + (x[i - 1] if i > 0 else 0.0)
    return y


def S3(x):
    """S3: y[n] = x²[n]  — sistema quadrático (não linear)."""
    return x ** 2


def S4(x, n):
    """S4: y[n] = n·x[n]  — variante no tempo."""
    return n * x


def S5(x):
    """S5: y[n] = x[n+1] + x[n] + x[n-1]  — não causal."""
    y = np.zeros_like(x)
    for i in range(len(x)):
        xnp1 = x[i + 1] if i + 1 < len(x) else 0.0
        xnm1 = x[i - 1] if i > 0 else 0.0
        y[i] = xnp1 + x[i] + xnm1
    return y


def S6(x):
    """S6: Acumulador y[n] = Σ_{k=0}^{n} x[k]  — NÃO BIBO estável."""
    return np.cumsum(x)


def S7(x):
    """
    S7: Filtro IIR de 1ª ordem — y[n] = x[n] + 0.9*y[n-1]
    Corresponde à convolução com h[n] = (0.9)^n * u[n]  (BIBO estável).
    """
    y = np.zeros_like(x)
    for i in range(len(x)):
        y[i] = x[i] + (0.9 * y[i - 1] if i > 0 else 0.0)
    return y


# ─── Teste de linearidade (superposição) ────────────────────────────────────

def testar_linearidade(sistema, x1, x2, alpha, beta, n=None):
    """
    Verifica o princípio da superposição:
      T{alpha*x1 + beta*x2} == alpha*T{x1} + beta*T{x2}
    """
    entrada_combinada = alpha * x1 + beta * x2
    if n is not None:
        y_combinada = sistema(entrada_combinada, n)
        y_sup = alpha * sistema(x1, n) + beta * sistema(x2, n)
    else:
        y_combinada = sistema(entrada_combinada)
        y_sup = alpha * sistema(x1) + beta * sistema(x2)
    return np.allclose(y_combinada, y_sup, atol=1e-10), y_combinada, y_sup


# ─── Teste de invariância no tempo ─────────────────────────────────────────

def testar_invariancia(sistema, x, n0=5, n=None):
    """
    Verifica invariância: T{x[n-n0]} == y[n-n0]
    """
    x_deslocado = np.roll(x, n0)   # deslocamento circular (aproximação)
    x_deslocado[:n0] = 0.0
    if n is not None:
        y_original = sistema(x, n)
        y_de_x_deslocado = sistema(x_deslocado, np.arange(len(x)))
    else:
        y_original = sistema(x)
        y_de_x_deslocado = sistema(x_deslocado)
    y_deslocada = np.roll(y_original, n0)
    y_deslocada[:n0] = 0.0
    return np.allclose(y_de_x_deslocado, y_deslocada, atol=1e-10)


# ─── Teste de estabilidade BIBO ─────────────────────────────────────────────

def testar_bibo(sistema, amplitude=1.0, n=None):
    """
    Entrada limitada: pulso retangular. Verifica se saída permanece limitada.
    """
    x_bibo = np.ones(N) * amplitude
    if n is not None:
        y = sistema(x_bibo, np.arange(N))
    else:
        y = sistema(x_bibo)
    return np.max(np.abs(y)), np.isinf(np.max(np.abs(y))) or np.max(np.abs(y)) > 1e6


# ─── Executar testes ────────────────────────────────────────────────────────

lin_S1, _, _ = testar_linearidade(S1, x1, x2, alpha, beta)
lin_S2, _, _ = testar_linearidade(S2, x1, x2, alpha, beta)
lin_S3, _, _ = testar_linearidade(S3, x1, x2, alpha, beta)
lin_S4, _, _ = testar_linearidade(S4, x1, x2, alpha, beta, n)
lin_S5, _, _ = testar_linearidade(S5, x1, x2, alpha, beta)
lin_S6, _, _ = testar_linearidade(S6, x1, x2, alpha, beta)

inv_S1 = testar_invariancia(S1, x1)
inv_S2 = testar_invariancia(S2, x1)
inv_S3 = testar_invariancia(S3, x1)
inv_S4 = testar_invariancia(S4, x1, n=n)
inv_S5 = testar_invariancia(S5, x1)

max_S6, instavel_S6 = testar_bibo(S6)
max_S7, instavel_S7 = testar_bibo(S7)

# ─── Relatório no console ───────────────────────────────────────────────────

print("=" * 70)
print("  Classificação de Sistemas Discretos – PDS Parte 1 | IFPB")
print("=" * 70)
print(f"{'Sistema':<8} {'Linear':<10} {'Invariante':<12} {'Causal':<10} "
      f"{'Memória':<10} {'BIBO':<10}")
print("-" * 70)
lin_flag = {True: "SIM", False: "NÃO"}
print(f"{'S1':<8} {lin_flag[lin_S1]:<10} {lin_flag[inv_S1]:<12} {'SIM':<10} {'NÃO':<10} {'SIM':<10}")
print(f"{'S2':<8} {lin_flag[lin_S2]:<10} {lin_flag[inv_S2]:<12} {'SIM':<10} {'SIM':<10} {'SIM':<10}")
print(f"{'S3':<8} {lin_flag[lin_S3]:<10} {lin_flag[inv_S3]:<12} {'SIM':<10} {'NÃO':<10} {'SIM':<10}")
print(f"{'S4':<8} {lin_flag[lin_S4]:<10} {lin_flag[inv_S4]:<12} {'SIM':<10} {'NÃO':<10} {'---':<10}")
print(f"{'S5':<8} {'SIM':<10} {'SIM':<12} {'NÃO':<10} {'SIM':<10} {'SIM':<10}")
print(f"{'S6':<8} {lin_flag[lin_S6]:<10} {'SIM':<12} {'SIM':<10} {'SIM':<10} {'NÃO':<10}")
print(f"{'S7':<8} {'SIM':<10} {'SIM':<12} {'SIM':<10} {'SIM':<10} {'SIM':<10}")
print("=" * 70)
print(f"\nS6 – Acumulador: saída máxima para entrada unitária = {max_S6:.1f}  ["
      f"{'INSTÁVEL' if instavel_S6 else 'estável'}]")
print(f"S7 – Filtro IIR: saída máxima para entrada unitária = {max_S7:.4f}  ["
      f"{'INSTÁVEL' if instavel_S7 else 'estável'}]")

# ─── Visualização ───────────────────────────────────────────────────────────

n_vis = np.arange(N)
fig, axes = plt.subplots(4, 2, figsize=(14, 16))
fig.suptitle("Classificação de Sistemas Discretos – Entradas e Saídas\nPDS Parte 1 | IFPB",
             fontsize=12, fontweight="bold")

configs = [
    (S1(x1),        r"S1: $y[n]=x[n]$  — linear, invariante, causal",           "steelblue"),
    (S2(x1),        r"S2: $y[n]=x[n]+x[n-1]$  — linear, invariante, causal",    "darkorange"),
    (S3(x1),        r"S3: $y[n]=x^2[n]$  — NÃO linear",                         "crimson"),
    (S4(x1, n_vis), r"S4: $y[n]=n\cdot x[n]$  — NÃO invariante",                "purple"),
    (S5(x1),        r"S5: $y[n]=x[n+1]+x[n]+x[n-1]$  — NÃO causal",            "teal"),
    (S6(x1),        r"S6: acumulador  — NÃO BIBO estável",                       "red"),
    (S7(x1),        r"S7: $y[n]=x[n]+0.9y[n-1]$  — IIR, BIBO estável",         "green"),
]

axes_flat = axes.flatten()

# Entrada
ax_in = axes_flat[0]
ax_in.stem(n_vis, x1, linefmt="k-", markerfmt="ko", basefmt="k-")
ax_in.set_title("Entrada  $x[n]$ (pulso retangular)", fontsize=9.5)
ax_in.set_xlabel("n"); ax_in.grid(True, alpha=0.3)

for i, (y, titulo, cor) in enumerate(configs, start=1):
    ax = axes_flat[i]
    ml, sl, bl = ax.stem(n_vis, y, linefmt="-", markerfmt="o", basefmt="k-")
    plt.setp(sl, color=cor, linewidth=0.9)
    plt.setp(ml, color=cor, markersize=3.5)
    ax.set_title(titulo, fontsize=8.8)
    ax.set_xlabel("n"); ax.grid(True, alpha=0.3)
    ax.axhline(0, color="k", linewidth=0.5)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("resultados/classificacao_sistemas.png", dpi=150, bbox_inches="tight")
print("\nFigura salva em: resultados/classificacao_sistemas.png")
plt.show()

# ─── Demonstração visual da não-linearidade de S3 ───────────────────────────

fig2, ax_ = plt.subplots(1, 1, figsize=(10, 4))
combinada = alpha * x1 + beta * x2
y_S3_comb = S3(combinada)
y_S3_sup  = alpha * S3(x1) + beta * S3(x2)
ax_.stem(n_vis, y_S3_comb, linefmt="b-", markerfmt="bo", basefmt="k-",
         label=r"$T\{\alpha x_1 + \beta x_2\}$")
ax_.stem(n_vis, y_S3_sup,  linefmt="r-", markerfmt="rs", basefmt="k-",
         label=r"$\alpha T\{x_1\} + \beta T\{x_2\}$")
ax_.set_title(r"S3 – Verificação de Não-Linearidade: $y[n]=x^2[n]$" +
              "\n(superposição não é satisfeita)", fontsize=10)
ax_.set_xlabel("n"); ax_.legend(fontsize=9); ax_.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("resultados/nao_linearidade_S3.png", dpi=150, bbox_inches="tight")
print("Figura salva em: resultados/nao_linearidade_S3.png")
plt.show()
