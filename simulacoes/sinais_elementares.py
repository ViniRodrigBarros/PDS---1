"""
Simulação 1 – Sequências Elementares
=====================================
Processamento Digital de Sinais – IFPB
Parte 1: Modelagem de Sinais e Sistemas Discretos

Referências:
  Oppenheim & Schafer, Discrete-Time Signal Processing, Cap. 1
  Proakis & Manolakis, Digital Signal Processing, Cap. 1
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ─── Funções das sequências elementares ─────────────────────────────────────

def impulso(n):
    """Delta de Kronecker: delta[n] = 1 se n==0, 0 caso contrário."""
    return (n == 0).astype(float)


def degrau(n):
    """Degrau unitário: u[n] = 1 se n >= 0, 0 caso contrário."""
    return (n >= 0).astype(float)


def rampa(n):
    """Rampa unitária: r[n] = n*u[n]."""
    return n * degrau(n)


def exponencial_real(n, a, A=1.0):
    """Exponencial real: x[n] = A * a^n * u[n]."""
    return A * (a ** n) * degrau(n)


def exponencial_complexa(n, omega0, sigma=0.0, A=1.0):
    """
    Exponencial complexa: x[n] = A * e^((sigma + j*omega0)*n) * u[n]
    Retorna parte real e imaginária separadamente.
    """
    x = A * np.exp((sigma + 1j * omega0) * n) * degrau(n)
    return x


def cosseno_discreto(n, omega0, phi=0.0, A=1.0):
    """Cosseno discreto: x[n] = A*cos(omega0*n + phi)."""
    return A * np.cos(omega0 * n + phi)


# ─── Intervalo de tempo discreto ────────────────────────────────────────────

n = np.arange(-10, 41)   # n de -10 a 40

# ─── Computação das sequências ──────────────────────────────────────────────

delta = impulso(n)
u = degrau(n)
r = rampa(n)

# Exponenciais reais com diferentes bases
a_estavel = 0.8      # |a| < 1 → decrescente (estável)
a_instavel = 1.1     # |a| > 1 → crescente (instável)
a_alterna = -0.8     # a < 0  → alternante

exp_est = exponencial_real(n, a_estavel)
exp_inst = exponencial_real(n, a_instavel)
exp_alt = exponencial_real(n, a_alterna)

# Exponencial complexa: sigma=−0.05, omega0=pi/6
omega0 = np.pi / 6
sigma = -0.05
x_complexa = exponencial_complexa(n, omega0, sigma)

# Cossenoide discreta pura
cos_sinal = cosseno_discreto(n, omega0=np.pi / 8, phi=0, A=1.0)

# ─── Visualização ───────────────────────────────────────────────────────────

fig = plt.figure(figsize=(14, 16))
fig.suptitle("Sequências Elementares – PDS Parte 1\nIFPB – Eng. Computação / Telemática",
             fontsize=13, fontweight="bold")

gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.6, wspace=0.4)

def plot_stem(ax, n, x, titulo, cor="steelblue", ylim=None):
    markerline, stemlines, baseline = ax.stem(n, x, linefmt="-",
                                               markerfmt="o",
                                               basefmt="k-")
    plt.setp(stemlines, color=cor, linewidth=1.0)
    plt.setp(markerline, color=cor, markersize=4)
    ax.set_title(titulo, fontsize=10)
    ax.set_xlabel("n", fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.axhline(0, color="k", linewidth=0.5)
    if ylim:
        ax.set_ylim(ylim)

# Linha 1: Impulso e Degrau
ax1 = fig.add_subplot(gs[0, 0])
plot_stem(ax1, n, delta, r"Impulso Unitário  $\delta[n]$", cor="navy")

ax2 = fig.add_subplot(gs[0, 1])
plot_stem(ax2, n, u, r"Degrau Unitário  $u[n]$", cor="darkorange")

# Linha 2: Rampa e Exponencial estável
ax3 = fig.add_subplot(gs[1, 0])
plot_stem(ax3, n, r, r"Rampa  $r[n] = n \cdot u[n]$", cor="green")

ax4 = fig.add_subplot(gs[1, 1])
plot_stem(ax4, n, exp_est,
          r"Exponencial Real Estável  $x[n] = (0.8)^n u[n]$", cor="teal")

# Linha 3: Exponencial instável e alternante
ax5 = fig.add_subplot(gs[2, 0])
plot_stem(ax5, n, exp_inst,
          r"Exponencial Real Instável  $x[n] = (1.1)^n u[n]$", cor="crimson")

ax6 = fig.add_subplot(gs[2, 1])
plot_stem(ax6, n, exp_alt,
          r"Exponencial Alternante  $x[n] = (-0.8)^n u[n]$", cor="purple")

# Linha 4: Parte real e imaginária da exponencial complexa
ax7 = fig.add_subplot(gs[3, 0])
plot_stem(ax7, n, x_complexa.real,
          r"Exp. Complexa – Parte Real  $\Re\{e^{(\sigma+j\omega_0)n}\}$",
          cor="dodgerblue")
ax7.set_title(
    r"Exp. Complexa – Parte Real  $\sigma=-0.05,\;\omega_0=\pi/6$",
    fontsize=9)

ax8 = fig.add_subplot(gs[3, 1])
plot_stem(ax8, n, cos_sinal,
          r"Cossenoide  $x[n] = \cos(\pi n/8)$", cor="darkcyan")

plt.savefig("resultados/sinais_elementares.png", dpi=150, bbox_inches="tight")
print("Figura salva em: resultados/sinais_elementares.png")
plt.show()

# ─── Verificações numéricas ─────────────────────────────────────────────────

print("\n=== Verificações Numéricas ===")

# Propriedade de amostragem do impulso
k = 5
x_teste = np.where(n == 0, 1.0, 0.5 * n)  # sinal arbitrário
soma_impulso = np.sum(x_teste * impulso(n - k))
print(f"Propriedade de amostragem: Σ x[n]·δ[n-{k}] = x[{k}] = {x_teste[n == k][0]:.4f}")
print(f"  Resultado da soma: {soma_impulso:.4f}")

# Relação delta/degrau
delta_via_degrau = degrau(n) - degrau(n - 1)
print(f"\nRelação δ[n] = u[n] - u[n-1] verificada: "
      f"{np.allclose(delta, delta_via_degrau)}")

# Período do cosseno: omega0 = pi/8, N = 2*pi/(pi/8) = 16
N = int(2 * np.pi / (np.pi / 8))
print(f"\nPeríodo do cosseno ω₀=π/8: N = {N} amostras")
