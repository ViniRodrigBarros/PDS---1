"""
Simulação 3 – Energia e Potência de Sinais Discretos
=====================================================
Processamento Digital de Sinais – IFPB
Parte 1: Modelagem de Sinais e Sistemas Discretos

Conceitos demonstrados:
  - Energia total de sinais de energia finita
  - Potência média de sinais periódicos (potência finita)
  - Convergência da energia em função do intervalo de cálculo
  - Aplicação: caracterização energética de sinais de sensores

Referências:
  Oppenheim & Schafer, Discrete-Time Signal Processing, Seção 2.7
  Proakis & Manolakis, Digital Signal Processing, Seção 1.1
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec


# ─── Funções auxiliares ─────────────────────────────────────────────────────

def energia(x):
    """Energia total: E = Σ |x[n]|² (soma sobre todo o vetor fornecido)."""
    return np.sum(np.abs(x) ** 2)


def potencia_media(x):
    """Potência média: P = (1/N) Σ |x[n]|²."""
    return np.mean(np.abs(x) ** 2)


def energia_acumulada(x):
    """Energia acumulada para observar convergência: E[k] = Σ_{n=0}^{k} |x[n]|²"""
    return np.cumsum(np.abs(x) ** 2)


# ─── Definição dos sinais ───────────────────────────────────────────────────

N_max = 200    # comprimento do vetor de análise
n = np.arange(0, N_max)

# 1) Impulso unitário — sinal de energia finita (E = 1)
delta = (n == 0).astype(float)

# 2) Exponencial decrescente — sinal de energia finita
#    x[n] = (0.9)^n * u[n]; E = 1/(1-0.9^2) = 1/(1-0.81) ≈ 5.263
a = 0.9
exp_dec = a ** n

# 3) Degrau unitário — sinal de potência (E=∞, P=1)
degrau = np.ones(N_max)

# 4) Cossenoide — sinal de potência (P = A²/2)
A_cos = 2.0
omega0 = np.pi / 8
cos_sinal = A_cos * np.cos(omega0 * n)

# 5) Sinal de vibração amortecida (sensor)
#    x[n] = cos(pi*n/6) * (0.85)^n — sinal de energia finita
vibr = np.cos(np.pi * n / 6) * (0.85 ** n)

# ─── Cálculo analítico vs numérico ─────────────────────────────────────────

# Exponencial: E_analitica = 1 / (1 - a^2)
E_exp_analitico = 1.0 / (1 - a ** 2)

# Cossenoide: P_analitica = A^2 / 2
P_cos_analitico = A_cos ** 2 / 2.0

# ─── Impressão de resultados ────────────────────────────────────────────────

print("=" * 55)
print("  Energia e Potência de Sinais Discretos")
print("  PDS – Parte 1 | IFPB")
print("=" * 55)

print("\n[1] Impulso unitário δ[n]")
print(f"    Energia numérica  : {energia(delta):.4f}")
print(f"    Energia analítica : 1.0000")
print(f"    Potência média    : {potencia_media(delta):.6f}  (→ 0 para N→∞)")

print("\n[2] Exponencial decrescente x[n] = (0.9)ⁿ u[n]")
print(f"    Energia numérica  : {energia(exp_dec):.4f}  (N={N_max})")
print(f"    Energia analítica : {E_exp_analitico:.4f}  [1/(1-a²)]")
print(f"    Potência média    : {potencia_media(exp_dec):.6f}  (→ 0 para N→∞)")
print(f"    Classificação     : sinal de ENERGIA finita")

print("\n[3] Degrau unitário u[n]")
print(f"    Energia numérica  : {energia(degrau):.1f}  (N={N_max})")
print(f"    Energia analítica : ∞")
print(f"    Potência média    : {potencia_media(degrau):.4f}  (→ 1 para N→∞)")
print(f"    Classificação     : sinal de POTÊNCIA finita")

print(f"\n[4] Cossenoide x[n] = {A_cos}·cos(πn/8)")
print(f"    Energia numérica  : {energia(cos_sinal):.4f}  (N={N_max})")
print(f"    Potência numérica : {potencia_media(cos_sinal):.4f}")
print(f"    Potência analítica: {P_cos_analitico:.4f}  [A²/2]")
print(f"    Classificação     : sinal de POTÊNCIA finita")

print(f"\n[5] Vibração amortecida x[n] = cos(πn/6)·(0.85)ⁿ")
print(f"    Energia numérica  : {energia(vibr):.4f}  (N={N_max})")
print(f"    Potência numérica : {potencia_media(vibr):.6f}  (→ 0 para N→∞)")
print(f"    Classificação     : sinal de ENERGIA finita")
print("=" * 55)

# ─── Convergência da energia ────────────────────────────────────────────────

E_acc_exp  = energia_acumulada(exp_dec)
E_acc_vibr = energia_acumulada(vibr)
E_acc_cos  = energia_acumulada(cos_sinal)

# ─── Visualização ───────────────────────────────────────────────────────────

fig = plt.figure(figsize=(14, 14))
fig.suptitle("Energia e Potência de Sinais Discretos – PDS Parte 1\nIFPB",
             fontsize=13, fontweight="bold")
gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.6, wspace=0.35)

n_plot = n[:80]    # exibir apenas as primeiras 80 amostras nos stems

# ── Sinais ──────────────────────────────────────────────────────────────────
ax1 = fig.add_subplot(gs[0, 0])
ax1.stem(n_plot, exp_dec[:80], linefmt="b-", markerfmt="bo", basefmt="k-")
ax1.set_title(r"Exp. Decrescente: $x[n]=(0.9)^n u[n]$" + f"\nE={energia(exp_dec):.3f}",
              fontsize=9)
ax1.set_xlabel("n"); ax1.grid(True, alpha=0.3)

ax2 = fig.add_subplot(gs[0, 1])
ax2.stem(n_plot, cos_sinal[:80], linefmt="r-", markerfmt="ro", basefmt="k-")
ax2.set_title(r"Cossenoide: $x[n]=2\cos(\pi n/8)$" +
              f"\nP={potencia_media(cos_sinal):.3f} (analítico: {P_cos_analitico:.3f})",
              fontsize=9)
ax2.set_xlabel("n"); ax2.grid(True, alpha=0.3)

ax3 = fig.add_subplot(gs[1, 0])
ax3.stem(n_plot, vibr[:80], linefmt="g-", markerfmt="go", basefmt="k-")
ax3.set_title(r"Vibração Amortecida: $x[n]=\cos(\pi n/6)\cdot(0.85)^n$" +
              f"\nE={energia(vibr):.3f}", fontsize=9)
ax3.set_xlabel("n"); ax3.grid(True, alpha=0.3)

ax4 = fig.add_subplot(gs[1, 1])
ax4.stem(n_plot, degrau[:80], linefmt="m-", markerfmt="mo", basefmt="k-")
ax4.set_title(r"Degrau: $u[n]$" +
              f"\nP={potencia_media(degrau):.3f}  (analítico: 1.000)", fontsize=9)
ax4.set_xlabel("n"); ax4.grid(True, alpha=0.3)

# ── Convergência da energia ─────────────────────────────────────────────────
ax5 = fig.add_subplot(gs[2, 0])
ax5.plot(n, E_acc_exp,  "b-o", markersize=2, label=r"$(0.9)^n$")
ax5.plot(n, E_acc_vibr, "g-s", markersize=2, label=r"vibração amortecida")
ax5.axhline(E_exp_analitico, color="b", linestyle="--", linewidth=1.2,
            label=f"E analítica = {E_exp_analitico:.3f}")
ax5.set_title("Convergência da Energia\n(Sinais de Energia Finita)", fontsize=9)
ax5.set_xlabel("N amostras"); ax5.set_ylabel("E acumulada")
ax5.legend(fontsize=8); ax5.grid(True, alpha=0.3)

# ── Potência média convergindo ──────────────────────────────────────────────
ax6 = fig.add_subplot(gs[2, 1])
P_running_cos = np.cumsum(cos_sinal ** 2) / (n + 1)
P_running_deg = np.cumsum(degrau ** 2) / (n + 1)
ax6.plot(n, P_running_cos, "r-", linewidth=1.5, label=r"cossenoide $2\cos(\pi n/8)$")
ax6.plot(n, P_running_deg, "m-", linewidth=1.5, label=r"degrau $u[n]$")
ax6.axhline(P_cos_analitico, color="r", linestyle="--", linewidth=1.0,
            label=f"P analítica cossenoide = {P_cos_analitico:.2f}")
ax6.axhline(1.0, color="m", linestyle="--", linewidth=1.0,
            label="P analítica degrau = 1.00")
ax6.set_title("Convergência da Potência Média\n(Sinais de Potência Finita)", fontsize=9)
ax6.set_xlabel("N amostras"); ax6.set_ylabel("Potência média")
ax6.legend(fontsize=7.5); ax6.grid(True, alpha=0.3)

plt.savefig("resultados/energia_potencia.png", dpi=150, bbox_inches="tight")
print("\nFigura salva em: resultados/energia_potencia.png")
plt.show()
