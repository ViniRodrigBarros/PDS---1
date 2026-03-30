"""
Simulação 2 – Operações com Sinais Discretos
=============================================
Processamento Digital de Sinais – IFPB
Parte 1: Modelagem de Sinais e Sistemas Discretos

Operações demonstradas:
  1. Deslocamento temporal (atraso e avanço)
  2. Inversão temporal (reflexão)
  3. Escalonamento de amplitude
  4. Combinação linear de sinais

Referências:
  Oppenheim & Schafer, Discrete-Time Signal Processing, Seção 2.1
  Proakis & Manolakis, Digital Signal Processing, Seção 1.3
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec


# ─── Sinal base ─────────────────────────────────────────────────────────────

def sinal_base(n):
    """
    Sinal base: cosseno amortecido simulando vibração de sensor.
    x[n] = cos(pi*n/6) * (0.85)^n * u[n]
    Representa a resposta ao impulso de um sistema vibratório amortecido.
    """
    u = (n >= 0).astype(float)
    return np.cos(np.pi * n / 6) * (0.85 ** n) * u


# ─── Operações ──────────────────────────────────────────────────────────────

def deslocar(x, n, n0):
    """
    Deslocamento temporal: y[n] = x[n - n0]
    n0 > 0: atraso; n0 < 0: avanço
    """
    return sinal_base(n - n0)


def inverter(n):
    """Inversão temporal: y[n] = x[-n]"""
    return sinal_base(-n)


def escalar(x, alpha):
    """Escalonamento de amplitude: y[n] = alpha * x[n]"""
    return alpha * x


def combinacao_linear(n, a1, a2, n0=3):
    """y[n] = a1*x[n] + a2*x[n - n0] (combinação linear de versões)"""
    return a1 * sinal_base(n) + a2 * sinal_base(n - n0)


# ─── Vetor de tempo ─────────────────────────────────────────────────────────

n = np.arange(-15, 40)
x = sinal_base(n)

# ─── Sinais derivados ───────────────────────────────────────────────────────

# Deslocamentos
x_atraso5 = deslocar(x, n, n0=5)     # atraso de 5 amostras
x_avanco3 = deslocar(x, n, n0=-3)    # avanço de 3 amostras

# Inversão temporal
x_inv = inverter(n)

# Escalonamentos
x_2x = escalar(x, 2.0)
x_meia = escalar(x, 0.5)
x_neg = escalar(x, -1.0)

# Combinação linear: eco simulado
x_eco = combinacao_linear(n, a1=1.0, a2=0.6, n0=8)

# ─── Visualização ───────────────────────────────────────────────────────────

fig = plt.figure(figsize=(14, 18))
fig.suptitle("Operações com Sinais Discretos – PDS Parte 1\nIFPB",
             fontsize=13, fontweight="bold")
gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.65, wspace=0.35)


def stem_op(ax, n, x, titulo, cor="steelblue"):
    ml, sl, bl = ax.stem(n, x, linefmt=f"-", markerfmt=f"o",
                         basefmt="k-")
    plt.setp(sl, color=cor, linewidth=0.9)
    plt.setp(ml, color=cor, markersize=3.5)
    ax.set_title(titulo, fontsize=9.5)
    ax.set_xlabel("n", fontsize=8)
    ax.grid(True, alpha=0.3)
    ax.axhline(0, color="k", linewidth=0.5)


# Linha 0: sinal original
ax0 = fig.add_subplot(gs[0, :])
stem_op(ax0, n, x, r"Sinal Original  $x[n] = \cos(\pi n/6)\cdot(0.85)^n\cdot u[n]$",
        cor="steelblue")

# Linha 1: deslocamentos
ax1 = fig.add_subplot(gs[1, 0])
stem_op(ax1, n, x_atraso5,
        r"Atraso: $y[n] = x[n-5]$", cor="darkorange")

ax2 = fig.add_subplot(gs[1, 1])
stem_op(ax2, n, x_avanco3,
        r"Avanço: $y[n] = x[n+3]$", cor="green")

# Linha 2: inversão e escalonamento
ax3 = fig.add_subplot(gs[2, 0])
stem_op(ax3, n, x_inv,
        r"Inversão Temporal: $y[n] = x[-n]$", cor="crimson")

ax4 = fig.add_subplot(gs[2, 1])
# Sobreposição: original vs escalonados
ax4.stem(n, x_2x,   linefmt="b-", markerfmt="bo",  basefmt="k-",
         label=r"$2x[n]$")
ax4.stem(n, x_meia, linefmt="g-", markerfmt="gs",  basefmt="k-",
         label=r"$0.5x[n]$")
ax4.stem(n, x_neg,  linefmt="r-", markerfmt="r^",  basefmt="k-",
         label=r"$-x[n]$")
ax4.set_title("Escalonamento de Amplitude", fontsize=9.5)
ax4.set_xlabel("n", fontsize=8)
ax4.legend(fontsize=8)
ax4.grid(True, alpha=0.3)
ax4.axhline(0, color="k", linewidth=0.5)

# Linha 3: combinação linear (eco)
ax5 = fig.add_subplot(gs[3, :])
ax5.stem(n, x,     linefmt="b-", markerfmt="bo", basefmt="k-",
         label=r"$x[n]$ (original)")
ax5.stem(n, x_eco, linefmt="r-", markerfmt="rs", basefmt="k-",
         label=r"$x[n] + 0.6\,x[n-8]$ (eco)")
ax5.set_title(r"Combinação Linear – Modelo de Eco:  $y[n] = x[n] + 0.6\,x[n-8]$",
              fontsize=10)
ax5.set_xlabel("n", fontsize=8)
ax5.legend(fontsize=9)
ax5.grid(True, alpha=0.3)
ax5.axhline(0, color="k", linewidth=0.5)

plt.savefig("resultados/operacoes_sinais.png", dpi=150, bbox_inches="tight")
print("Figura salva em: resultados/operacoes_sinais.png")
plt.show()

# ─── Verificações ───────────────────────────────────────────────────────────

print("\n=== Verificações das Operações ===")

# O atraso de n0=5 equivale a indexar x com n-5
x_manual_atraso = sinal_base(n - 5)
print(f"Atraso por indexação == deslocar(): {np.allclose(x_atraso5, x_manual_atraso)}")

# Inversão: x_inv[n] no índice k deve ser igual a x[n] avaliado em -k
idx_teste = 4
n_val = n[idx_teste]
print(f"Inversão: x_inv(n={n_val}) = {x_inv[idx_teste]:.6f}  |  "
      f"x(-n={-n_val}) = {sinal_base(np.array([-n_val]))[0]:.6f}")

# Linearidade da combinação
a1, a2 = 1.0, 0.6
n0_eco = 8
y_direto = a1 * sinal_base(n) + a2 * sinal_base(n - n0_eco)
print(f"Combinação linear verificada: {np.allclose(x_eco, y_direto)}")
