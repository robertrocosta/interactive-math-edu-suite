#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera figuras didáticas 100% vetoriais (PDF Type 42) para o Resumão de Matemática do ENEM.
Cada figura ilustra visualmente os conceitos principais para quem está aprendendo do zero.
"""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Wedge, Arc

plt.rcParams['pdf.fonttype'] = 42
plt.rcParams['ps.fonttype'] = 42
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.unicode_minus'] = False

OUT_DIR = os.path.join(os.path.dirname(__file__), "output", "figuras_enem")
os.makedirs(OUT_DIR, exist_ok=True)


def save_fig(fig, name):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, bbox_inches='tight', pad_inches=0.08, facecolor='white')
    plt.close(fig)
    print(f"Gerado: {path}")


# ==============================================================================
# 1. ESCALA LINEAR, ÁREA E VOLUME + REGRA DE TRÊS DIRETA VS INVERSA
# ==============================================================================
def fig01_escala_proporcao():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 3.8), gridspec_kw={'width_ratios': [1.18, 1.0]})
    fig.patch.set_facecolor('white')

    ax1.set_xlim(0, 10.8)
    ax1.set_ylim(0, 5.2)
    ax1.axis('off')
    ax1.set_title("Armadilha Clássica do ENEM: Escala k, Área k² e Volume k³",
                  fontsize=10.4, fontweight='bold', color='#1e3a8a', pad=8)

    # Cubinho 1x1x1
    ax1.add_patch(patches.Rectangle((0.4, 1.6), 1.0, 1.0, facecolor='#93c5fd', edgecolor='#1e40af', lw=2))
    ax1.add_patch(Polygon([[0.4, 2.6], [0.8, 2.95], [1.8, 2.95], [1.4, 2.6]], facecolor='#bfdbfe', edgecolor='#1e40af', lw=1.6))
    ax1.add_patch(Polygon([[1.4, 1.6], [1.8, 1.95], [1.8, 2.95], [1.4, 2.6]], facecolor='#60a5fa', edgecolor='#1e40af', lw=1.6))
    ax1.text(0.9, 1.15, "Lado = 1", ha='center', fontsize=9, fontweight='bold', color='#1e3a8a')
    ax1.text(0.9, 0.55, "Área face = 1\nVolume = 1", ha='center', fontsize=8.3, color='#334155')

    # Seta x2
    ax1.annotate("", xy=(3.7, 2.3), xytext=(2.1, 2.3),
                 arrowprops=dict(arrowstyle="->", lw=2.5, color='#d97706'))
    ax1.text(2.9, 2.75, "Dobra o lado\n(× 2)", ha='center', fontsize=8.8, fontweight='bold', color='#b45309')

    # Cubão 2x2x2 dividido em 8 cubinhos
    ox, oy = 4.0, 1.25
    for ix in range(2):
        for iy in range(2):
            ax1.add_patch(patches.Rectangle((ox + ix * 0.95, oy + iy * 0.95), 0.95, 0.95,
                                            facecolor='#fcd34d', edgecolor='#92400e', lw=1.5))
    for ix in range(2):
        for iz in range(2):
            dx, dy = iz * 0.36, iz * 0.32
            x0, y0 = ox + ix * 0.95 + dx, oy + 1.9 + dy
            ax1.add_patch(Polygon([[x0, y0], [x0 + 0.36, y0 + 0.32], [x0 + 1.31, y0 + 0.32], [x0 + 0.95, y0]],
                                  facecolor='#fde68a', edgecolor='#92400e', lw=1.3))
    for iy in range(2):
        for iz in range(2):
            dx, dy = iz * 0.36, iz * 0.32
            x0, y0 = ox + 1.9 + dx, oy + iy * 0.95 + dy
            ax1.add_patch(Polygon([[x0, y0], [x0 + 0.36, y0 + 0.32], [x0 + 0.36, y0 + 1.27], [x0, y0 + 0.95]],
                                  facecolor='#f59e0b', edgecolor='#92400e', lw=1.3))

    ax1.text(5.1, 0.72, "Lado = 2 (× 2)", ha='center', fontsize=9, fontweight='bold', color='#92400e')

    # Caixa resumo mais larga
    ax1.add_patch(FancyBboxPatch((7.05, 0.7), 3.45, 3.85, boxstyle="round,pad=0.12",
                                 facecolor='#fef2f2', edgecolor='#ef4444', lw=1.8))
    ax1.text(8.77, 4.15, "FATOR k = 2", ha='center', fontsize=9.8, fontweight='bold', color='#991b1b')
    ax1.text(8.77, 3.35, "Comprimento:\nmultiplica por k = 2", ha='center', fontsize=8.4, color='#1e293b')
    ax1.text(8.77, 2.30, "Área (2D):\nmultiplica por k² = 4", ha='center', fontsize=8.6, fontweight='bold', color='#b91c1c')
    ax1.text(8.77, 1.25, "Volume (3D):\nmultiplica por k³ = 8", ha='center', fontsize=8.6, fontweight='bold', color='#991b1b')

    # Painel direito: Direta vs Inversa
    ax2.set_xlim(0, 10.4)
    ax2.set_ylim(0, 5.2)
    ax2.axis('off')
    ax2.set_title("Regra de Três: Quando Cruzar vs. Multiplicar Reto",
                  fontsize=10.4, fontweight='bold', color='#065f46', pad=8)

    ax2.add_patch(FancyBboxPatch((0.25, 2.75), 9.9, 2.1, boxstyle="round,pad=0.1",
                                 facecolor='#ecfdf5', edgecolor='#10b981', lw=1.8))
    ax2.text(5.2, 4.5, "DIRETAMENTE PROPORCIONAL (Sobe ↑ e Sobe ↑)", ha='center',
             fontsize=8.9, fontweight='bold', color='#065f46')
    ax2.text(5.2, 3.92, "Ex.: Mais pães → Mais reais   |   Multiplica CRUZADO (X)", ha='center',
             fontsize=8.3, color='#1e293b')
    ax2.text(3.2, 3.25, "a  ───────  b\nc  ───────  x", ha='center', va='center', fontsize=9.2,
             fontweight='bold', color='#065f46', family='monospace')
    ax2.text(7.2, 3.25, "a · x = b · c", ha='center', va='center', fontsize=10.2, fontweight='bold',
             color='#065f46', bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='#10b981'))

    ax2.add_patch(FancyBboxPatch((0.25, 0.25), 9.9, 2.1, boxstyle="round,pad=0.1",
                                 facecolor='#fff7ed', edgecolor='#f97316', lw=1.8))
    ax2.text(5.2, 2.0, "INVERSAMENTE PROPORCIONAL (Sobe ↑ e Desce ↓)", ha='center',
             fontsize=8.9, fontweight='bold', color='#9a3412')
    ax2.text(5.2, 1.42, "Ex.: Mais velocidade → Menos tempo   |   Multiplica RETO (═)", ha='center',
             fontsize=8.3, color='#1e293b')
    ax2.text(3.2, 0.75, "a  ═══════  b\nc  ═══════  x", ha='center', va='center', fontsize=9.2,
             fontweight='bold', color='#9a3412', family='monospace')
    ax2.text(7.2, 0.75, "c · x = a · b", ha='center', va='center', fontsize=10.2, fontweight='bold',
             color='#9a3412', bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='#f97316'))

    save_fig(fig, "fig01_escala_proporcao.pdf")


# ==============================================================================
# 2. ESTATÍSTICA: MÉDIA, MEDIANA, MODA E DISPERSÃO
# ==============================================================================
def fig02_estatistica():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 3.6))
    fig.patch.set_facecolor('white')

    dados = [2, 4, 4, 5, 15]
    cores = ['#93c5fd', '#34d399', '#34d399', '#3b82f6', '#f87171']
    ax1.bar(range(1, 6), dados, color=cores, edgecolor='#1e293b', linewidth=1.2, width=0.55)
    for idx, val in enumerate(dados):
        ax1.text(idx + 1, val + 0.45, str(val), ha='center', fontsize=10, fontweight='bold', color='#0f172a')

    ax1.axhline(6.0, color='#dc2626', linestyle='--', linewidth=2.0, label='Média = (2+4+4+5+15)/5 = 6,0')
    ax1.annotate('Moda = 4\n(mais repete)', xy=(2.45, 4.1), xytext=(1.35, 9.7),
                 arrowprops=dict(arrowstyle='->', color='#059669', lw=1.6),
                 fontsize=8.6, fontweight='bold', color='#065f46',
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#ecfdf5', edgecolor='#10b981'))
    ax1.annotate('Mediana = 4\n(termo do meio\ncom lista em ordem!)', xy=(3.0, 4.3), xytext=(2.85, 11.4),
                 arrowprops=dict(arrowstyle='->', color='#1d4ed8', lw=1.6),
                 fontsize=8.3, fontweight='bold', color='#1e3a8a',
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#eff6ff', edgecolor='#3b82f6'))
    ax1.text(4.85, 16.0, 'Valor extremo (15)\npuxa a MÉDIA!', ha='right', fontsize=8.0,
             fontweight='bold', color='#991b1b')

    ax1.set_xticks(range(1, 6))
    ax1.set_xticklabels(['1º', '2º', '3º (Meio)', '4º', '5º'], fontsize=9)
    ax1.set_ylim(0, 18.2)
    ax1.set_title("Notas [2, 4, 4, 5, 15]: Média vs. Mediana vs. Moda",
                  fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax1.legend(loc='upper left', fontsize=8.2, frameon=True, facecolor='white')
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)

    # Painel 2: Desvio Padrão (legenda no topo com folga)
    tent = [1, 2, 3, 4, 5]
    a_estavel = [7.0, 7.2, 6.8, 7.1, 6.9]
    b_instavel = [3.0, 10.0, 4.0, 10.0, 8.0]
    ax2.plot(tent, a_estavel, 'o-', color='#059669', lw=2.5, markersize=8,
             label='Atleta A: [7,0; 7,2; 6,8; 7,1; 6,9] → Desvio BAIXO (Regular!)')
    ax2.plot(tent, b_instavel, 's--', color='#dc2626', lw=2.0, markersize=7,
             label='Atleta B: [3,0; 10,0; 4,0; 10,0; 8,0] → Desvio ALTO (Irregular!)')
    ax2.axhline(7.0, color='#64748b', linestyle=':', lw=1.5)
    ax2.text(5.08, 7.25, 'Média = 7,0', fontsize=8.3, color='#475569', ha='right')
    ax2.set_xticks(tent)
    ax2.set_xticklabels([f'Prova {i}' for i in tent], fontsize=8.8)
    ax2.set_ylim(1.5, 14.5)
    ax2.set_title("O que o ENEM cobra sobre Desvio Padrão: Regularidade",
                  fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax2.legend(loc='upper center', fontsize=8.0, frameon=True, facecolor='#f8fafc')
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)

    plt.tight_layout()
    save_fig(fig, "fig02_estatistica.pdf")


# ==============================================================================
# 3. CONVERSÃO DE UNIDADES (1 m³ = 1000 L) + DIAGRAMA DE VENN
# ==============================================================================
def fig03_unidades_venn():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 3.7), gridspec_kw={'width_ratios': [1.1, 1.0]})
    fig.patch.set_facecolor('white')

    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 5.2)
    ax1.axis('off')
    ax1.set_title("Conversões Campeãs: Volume, Capacidade e Velocidade",
                  fontsize=10.1, fontweight='bold', color='#1e3a8a', pad=8)

    ax1.add_patch(FancyBboxPatch((0.2, 2.5), 9.6, 2.4, boxstyle="round,pad=0.1",
                                 facecolor='#eff6ff', edgecolor='#3b82f6', lw=1.8))
    ax1.text(5.0, 4.55, "VOLUME (Sólido/Caixa)  ↔  CAPACIDADE (Líquido)", ha='center',
             fontsize=9.1, fontweight='bold', color='#1e40af')
    boxes = [
        (0.50, "1 m³", "= 1.000 Litros", "#dbeafe", "#1d4ed8"),
        (3.68, "1 dm³", "= 1 Litro", "#dcfce7", "#047857"),
        (6.85, "1 cm³", "= 1 mL", "#fef3c7", "#b45309"),
    ]
    for bx, t1, t2, bg, fg in boxes:
        ax1.add_patch(FancyBboxPatch((bx, 2.75), 2.65, 1.45, boxstyle="round,pad=0.08",
                                     facecolor=bg, edgecolor=fg, lw=1.6))
        ax1.text(bx + 1.32, 3.72, t1, ha='center', fontsize=11, fontweight='bold', color=fg)
        ax1.text(bx + 1.32, 3.12, t2, ha='center', fontsize=9.1, fontweight='bold', color='#1e293b')

    ax1.add_patch(FancyBboxPatch((0.2, 0.2), 9.6, 2.0, boxstyle="round,pad=0.1",
                                 facecolor='#f5f3ff', edgecolor='#8b5cf6', lw=1.8))
    ax1.text(2.7, 1.65, "km/h  ──────▶  m/s", ha='center', fontsize=9.4, fontweight='bold', color='#5b21b6')
    ax1.text(2.7, 1.25, "÷ 3,6", ha='center', fontsize=11, fontweight='bold', color='#dc2626')
    ax1.text(2.7, 0.72, "m/s   ──────▶  km/h", ha='center', fontsize=9.4, fontweight='bold', color='#5b21b6')
    ax1.text(2.7, 0.35, "× 3,6  (Ex: 72 km/h = 20 m/s)", ha='center', fontsize=8.3, fontweight='bold', color='#059669')

    ax1.plot([5.35, 5.35], [0.4, 2.0], color='#c4b5fd', lw=1.5)
    ax1.text(7.55, 1.65, "CUIDADO COM HORAS!", ha='center', fontsize=8.9, fontweight='bold', color='#991b1b')
    ax1.text(7.55, 1.12, "1,5 h = 1h 30min (NÃO 1h50!)", ha='center', fontsize=8.5, fontweight='bold', color='#1e293b')
    ax1.text(7.55, 0.55, "0,25 h = 15 min  |  1 h = 3.600 s", ha='center', fontsize=8.2, color='#475569')

    # Painel 2: Diagrama de Venn (aspect equal para círculos perfeitos)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 5.4)
    ax2.set_aspect('equal')
    ax2.axis('off')
    ax2.set_title("Diagrama de Venn: Comece Sempre pelo MEIO!",
                  fontsize=10.1, fontweight='bold', color='#065f46', pad=8)

    ax2.add_patch(FancyBboxPatch((0.35, 0.3), 9.3, 4.75, boxstyle="round,pad=0.08",
                                 facecolor='#f8fafc', edgecolor='#475569', lw=1.6))
    ax2.text(9.35, 4.75, "Universo U", ha='right', fontsize=8.2, fontweight='bold', color='#475569')

    c1 = Circle((3.65, 2.55), 1.68, facecolor='#93c5fd', alpha=0.45, edgecolor='#1d4ed8', lw=2.2)
    c2 = Circle((6.05, 2.55), 1.68, facecolor='#6ee7b7', alpha=0.45, edgecolor='#047857', lw=2.2)
    ax2.add_patch(c1)
    ax2.add_patch(c2)

    ax2.text(2.55, 4.48, "Conjunto A", ha='center', fontsize=9.3, fontweight='bold', color='#1d4ed8')
    ax2.text(7.05, 4.48, "Conjunto B", ha='center', fontsize=9.3, fontweight='bold', color='#047857')

    ax2.text(2.9, 2.7, "APENAS A", ha='center', fontsize=9.0, fontweight='bold', color='#1e3a8a')
    ax2.text(2.9, 2.25, "(A − B)", ha='center', fontsize=8.0, color='#1e3a8a')

    ax2.text(4.85, 2.65, "A e B\n(A ∩ B)", ha='center', va='center', fontsize=9.1, fontweight='bold',
             color='#991b1b', bbox=dict(boxstyle='round,pad=0.20', facecolor='#fef2f2', edgecolor='#ef4444'))

    ax2.text(6.8, 2.7, "APENAS B", ha='center', fontsize=9.0, fontweight='bold', color='#065f46')
    ax2.text(6.8, 2.25, "(B − A)", ha='center', fontsize=8.0, color='#065f46')

    ax2.text(4.95, 0.55, "Nenhum dos dois (fora dos círculos)", ha='center', fontsize=8.4,
             fontweight='bold', color='#475569')

    save_fig(fig, "fig03_unidades_venn.pdf")


# ==============================================================================
# 4. FUNÇÃO DO 1º GRAU (AFIM) + INTERSEÇÃO DE DOIS PLANOS
# ==============================================================================
def fig04_funcao_afim():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 3.6))
    fig.patch.set_facecolor('white')

    x = np.linspace(-2.3, 3.3, 200)
    y = 2 * x + 3
    ax1.axhline(0, color='#475569', lw=1.2)
    ax1.axvline(0, color='#475569', lw=1.2)
    ax1.grid(True, linestyle=':', alpha=0.5)
    ax1.plot(x, y, color='#1d4ed8', lw=2.8, label='f(x) = 2x + 3')

    ax1.plot(0, 3, 'o', color='#dc2626', markersize=8, zorder=5)
    ax1.annotate('b = 3 (Valor fixo inicial)\nCorta o eixo Y quando x = 0', xy=(0, 3), xytext=(-2.15, 6.2),
                 arrowprops=dict(arrowstyle='->', color='#dc2626', lw=1.6),
                 fontsize=8.2, fontweight='bold', color='#991b1b',
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#fef2f2', edgecolor='#ef4444'))

    ax1.plot(-1.5, 0, 'o', color='#7c3aed', markersize=8, zorder=5)
    ax1.annotate('Raiz (x = −1,5)\nOnde y = 0', xy=(-1.5, 0), xytext=(-2.15, -2.6),
                 arrowprops=dict(arrowstyle='->', color='#7c3aed', lw=1.6),
                 fontsize=8.2, fontweight='bold', color='#5b21b6',
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#f5f3ff', edgecolor='#8b5cf6'))

    ax1.plot([1, 2], [5, 5], '--', color='#059669', lw=2)
    ax1.plot([2, 2], [5, 7], '--', color='#059669', lw=2)
    ax1.plot(1, 5, 'o', color='#059669', markersize=6)
    ax1.plot(2, 7, 'o', color='#059669', markersize=6)
    ax1.text(1.5, 4.15, 'Δx = +1', ha='center', fontsize=8.6, fontweight='bold', color='#065f46')
    ax1.text(2.15, 6.0, 'Δy = +2\na = 2/1 = +2', va='center', fontsize=8.6, fontweight='bold', color='#065f46')

    ax1.set_xlim(-2.4, 3.6)
    ax1.set_ylim(-3.6, 9.6)
    ax1.set_xlabel("x (entrada)", fontsize=9)
    ax1.set_ylabel("y = f(x) (saída)", fontsize=9)
    ax1.set_title("Anatomia da Função Afim: f(x) = ax + b", fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax1.legend(loc='lower right', fontsize=8.5)

    # Painel 2: Comparação de dois planos (texto em região livre!)
    km = np.linspace(0, 25, 200)
    plano_a = 20 + 2 * km
    plano_b = 4 * km
    ax2.plot(km, plano_a, color='#1d4ed8', lw=2.6, label='Plano A: 20 + 2x (tem taxa fixa)')
    ax2.plot(km, plano_b, color='#d97706', lw=2.6, label='Plano B: 4x (sem taxa fixa)')
    ax2.plot(10, 40, 'o', color='#dc2626', markersize=9, zorder=6)
    ax2.axvline(10, color='#94a3b8', linestyle='--', lw=1.2)
    ax2.axhline(40, color='#94a3b8', linestyle='--', lw=1.2)
    ax2.annotate('Ponto de empate:\nx = 10 km → R$ 40', xy=(10, 40), xytext=(11.5, 16),
                 arrowprops=dict(arrowstyle='->', color='#dc2626', lw=1.6),
                 fontsize=8.4, fontweight='bold', color='#991b1b',
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#fef2f2', edgecolor='#ef4444'))
    ax2.text(3.2, 58, 'Para x < 10:\nPlano B é menor', fontsize=8.3, fontweight='bold', color='#b45309')
    ax2.text(17.5, 44, 'Para x > 10:\nPlano A é menor', fontsize=8.3, fontweight='bold', color='#1e40af')

    ax2.set_xlim(0, 24)
    ax2.set_ylim(0, 96)
    ax2.grid(True, linestyle=':', alpha=0.5)
    ax2.set_xlabel("x (ex.: km rodados)", fontsize=9)
    ax2.set_ylabel("Custo total (R$)", fontsize=9)
    ax2.set_title("Aplicação Clássica: Comparando Dois Planos", fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax2.legend(loc='upper left', fontsize=8.2)

    plt.tight_layout()
    save_fig(fig, "fig04_funcao_afim.pdf")


# ==============================================================================
# 5. FUNÇÃO DO 2º GRAU (PARÁBOLA, RAÍZES E VÉRTICE)
# ==============================================================================
def fig05_funcao_quadratica():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 3.7), gridspec_kw={'width_ratios': [1.35, 0.85]})
    fig.patch.set_facecolor('white')

    x = np.linspace(-1.8, 7.8, 300)
    y = -x**2 + 6*x + 7
    ax1.axhline(0, color='#475569', lw=1.2)
    ax1.axvline(0, color='#475569', lw=1.2)
    ax1.grid(True, linestyle=':', alpha=0.5)
    ax1.plot(x, y, color='#1d4ed8', lw=2.8, label='f(x) = −x² + 6x + 7  (a = −1 < 0)')

    ax1.axvline(3, color='#059669', linestyle='--', lw=1.6)
    ax1.plot(3, 16, 'o', color='#dc2626', markersize=9, zorder=6)
    ax1.plot(0, 7, 'o', color='#d97706', markersize=8, zorder=6)
    ax1.plot([-1, 7], [0, 0], 'o', color='#7c3aed', markersize=8, zorder=6)

    ax1.annotate('Vértice V = (xᵥ, yᵥ) = (3, 16)\nxᵥ = 3 → QUANDO atinge o máximo\nyᵥ = 16 → QUAL é o valor máximo',
                 xy=(3, 16), xytext=(3.85, 13.6),
                 arrowprops=dict(arrowstyle='->', color='#dc2626', lw=1.7),
                 fontsize=8.2, fontweight='bold', color='#991b1b',
                 bbox=dict(boxstyle='round,pad=0.22', facecolor='#fef2f2', edgecolor='#ef4444'))

    ax1.annotate('c = 7\n(corte em Y)', xy=(0, 7), xytext=(-1.65, 11.2),
                 arrowprops=dict(arrowstyle='->', color='#d97706', lw=1.6),
                 fontsize=8.2, fontweight='bold', color='#92400e',
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#fffbeb', edgecolor='#f59e0b'))

    ax1.text(-1.0, -3.0, 'x₁ = −1\n(Raiz)', ha='center', fontsize=8.2, fontweight='bold', color='#5b21b6')
    ax1.text(7.0, -3.0, 'x₂ = 7\n(Raiz)', ha='center', fontsize=8.2, fontweight='bold', color='#5b21b6')
    ax1.text(3.12, 1.5, 'Eixo de simetria:\nxᵥ = (x₁+x₂)/2 = 3', fontsize=8.1, fontweight='bold', color='#065f46')

    ax1.set_xlim(-2.0, 8.2)
    ax1.set_ylim(-4.5, 19.8)
    ax1.set_title("Parábola no ENEM: Raízes, Corte c e Vértice (xᵥ, yᵥ)", fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax1.legend(loc='upper left', fontsize=8.3)

    # Painel 2: Concavidade (posições bem espaçadas)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    ax2.set_title("Quem manda na boca da Parábola?", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    ax2.add_patch(FancyBboxPatch((0.35, 5.2), 9.3, 4.35, boxstyle="round,pad=0.1",
                                 facecolor='#ecfdf5', edgecolor='#10b981', lw=1.8))
    xp = np.linspace(-1.25, 1.25, 100)
    ax2.plot(2.25 + xp, 6.15 + 1.35 * xp**2, color='#059669', lw=3)
    ax2.plot(2.25, 6.15, 'o', color='#dc2626', markersize=7)
    ax2.text(6.6, 8.72, "a > 0  (Positivo)", ha='center', fontsize=9.8, fontweight='bold', color='#065f46')
    ax2.text(6.6, 6.95, "Boca para CIMA (∪)\nTem ponto MÍNIMO!\n(Ex.: custo mínimo)", ha='center', fontsize=8.6, color='#1e293b')

    ax2.add_patch(FancyBboxPatch((0.35, 0.35), 9.3, 4.35, boxstyle="round,pad=0.1",
                                 facecolor='#eff6ff', edgecolor='#3b82f6', lw=1.8))
    ax2.plot(2.25 + xp, 3.65 - 1.35 * xp**2, color='#1d4ed8', lw=3)
    ax2.plot(2.25, 3.65, 'o', color='#dc2626', markersize=7)
    ax2.text(6.6, 3.92, "a < 0  (Negativo)", ha='center', fontsize=9.8, fontweight='bold', color='#1e3a8a')
    ax2.text(6.6, 2.15, "Boca para BAIXO (∩)\nTem ponto MÁXIMO!\n(Ex.: altura ou lucro máx.)", ha='center', fontsize=8.6, color='#1e293b')

    plt.tight_layout()
    save_fig(fig, "fig05_funcao_quadratica.pdf")


# ==============================================================================
# 6. EXPONENCIAL (CRESCIMENTO E MEIA-VIDA) + PA VS PG
# ==============================================================================
def fig06_exp_papg():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 3.5))
    fig.patch.set_facecolor('white')

    t = np.linspace(0, 4, 200)
    y_cresc = 1 * (2 ** t)
    y_decai = 16 * (0.5 ** t)
    ax1.plot(t, y_cresc, color='#059669', lw=2.6, label='Crescente: y = 1 · 2ᵗ (dobra a cada passo)')
    ax1.plot(t, y_decai, color='#dc2626', lw=2.6, label='Decrescente: y = 16 · (1/2)ᵗ (meia-vida)')
    for ti in range(5):
        ax1.plot(ti, 1 * (2**ti), 'o', color='#059669', markersize=6)
        ax1.plot(ti, 16 * (0.5**ti), 's', color='#dc2626', markersize=6)
    ax1.annotate('Meia-vida:\n16 → 8 → 4 → 2 → 1', xy=(2, 4), xytext=(2.15, 8.2),
                 arrowprops=dict(arrowstyle='->', color='#dc2626', lw=1.5),
                 fontsize=8.4, fontweight='bold', color='#991b1b',
                 bbox=dict(boxstyle='round,pad=0.2', facecolor='#fef2f2', edgecolor='#ef4444'))
    ax1.set_xlim(-0.2, 4.3)
    ax1.set_ylim(0, 17.8)
    ax1.grid(True, linestyle=':', alpha=0.5)
    ax1.set_xlabel("Tempo (períodos)", fontsize=9)
    ax1.set_ylabel("Quantidade", fontsize=9)
    ax1.set_title("Função Exponencial: Base > 1 vs. 0 < Base < 1", fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax1.legend(loc='upper center', fontsize=8.0)

    n = np.array([1, 2, 3, 4, 5])
    pa = 2 + (n - 1) * 3
    pg = 2 * (2 ** (n - 1))
    ax2.plot(n, pa, 'o-', color='#1d4ed8', lw=2.4, markersize=7, label='PA (soma +3): 2, 5, 8, 11, 14 (Reta)')
    ax2.plot(n, pg, 's-', color='#9333ea', lw=2.4, markersize=7, label='PG (multiplica ×2): 2, 4, 8, 16, 32 (Curva)')
    pa_offsets = [(0, -2.5), (-0.12, 1.5), (-0.15, 1.4), (0.08, -2.5), (0.06, -2.5)]
    pg_offsets = [(0.14, 0.7), (0.14, -2.2), (0.14, -1.9), (-0.15, 1.4), (0.08, 1.0)]
    for i in range(len(n)):
        ax2.text(n[i] + pa_offsets[i][0], pa[i] + pa_offsets[i][1], str(pa[i]), fontsize=8.4, fontweight='bold', color='#1d4ed8')
        ax2.text(n[i] + pg_offsets[i][0], pg[i] + pg_offsets[i][1], str(pg[i]), fontsize=8.4, fontweight='bold', color='#7e22ce')
    ax2.set_xticks(n)
    ax2.set_xticklabels([f'a{i}' for i in n], fontsize=9)
    ax2.set_ylim(-2, 36.5)
    ax2.set_xlim(0.7, 5.45)
    ax2.grid(True, linestyle=':', alpha=0.5)
    ax2.set_title("PA (Soma Constante) vs. PG (Multiplicação Constante)", fontsize=10.1, fontweight='bold', color='#1e3a8a')
    ax2.legend(loc='upper left', fontsize=8.1)

    plt.tight_layout()
    save_fig(fig, "fig06_exp_papg.pdf")


# ==============================================================================
# 7. GEOMETRIA PLANA: ÁREAS INTUITIVAS + PITÁGORAS + SEMELHANÇA
# ==============================================================================
def fig07_geometria_plana():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 3.9), gridspec_kw={'width_ratios': [1.22, 1.0]})
    fig.patch.set_facecolor('white')

    ax1.set_xlim(0, 12.2)
    ax1.set_ylim(0, 6.2)
    ax1.set_aspect('equal')
    ax1.axis('off')
    ax1.set_title("Por que as Fórmulas de Área Funcionam? (Sem Decoreba)", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    # Retângulo + Triângulo
    ax1.add_patch(patches.Rectangle((0.35, 3.35), 2.75, 1.75, facecolor='#dbeafe', edgecolor='#1d4ed8', lw=2))
    ax1.text(1.72, 4.22, "A = b · h", ha='center', va='center', fontsize=10, fontweight='bold', color='#1e3a8a')
    ax1.text(1.72, 2.95, "Retângulo", ha='center', fontsize=8.4, fontweight='bold', color='#334155')

    ax1.add_patch(patches.Rectangle((3.75, 3.35), 2.75, 1.75, facecolor='#f1f5f9', edgecolor='#94a3b8', lw=1.2, ls='--'))
    ax1.add_patch(Polygon([[3.75, 3.35], [6.5, 3.35], [5.2, 5.1]], facecolor='#bbf7d0', edgecolor='#047857', lw=2))
    ax1.text(5.12, 3.95, "b · h / 2", ha='center', va='center', fontsize=9.6, fontweight='bold', color='#065f46')
    ax1.text(5.12, 2.95, "Triângulo = ½ retângulo", ha='center', fontsize=8.2, fontweight='bold', color='#065f46')

    # Trapézio
    ax1.add_patch(Polygon([[7.3, 3.35], [11.6, 3.35], [10.7, 5.1], [8.2, 5.1]], facecolor='#fde68a', edgecolor='#b45309', lw=2))
    ax1.text(9.45, 5.35, "b (menor)", ha='center', fontsize=8.2, color='#92400e', fontweight='bold')
    ax1.text(9.45, 2.95, "Trapézio: (B+b)·h / 2", ha='center', fontsize=8.4, fontweight='bold', color='#92400e')
    ax1.text(9.45, 4.18, "B (maior)", ha='center', fontsize=8.2, color='#92400e', fontweight='bold')

    # Losango
    ax1.add_patch(Polygon([[1.9, 0.55], [3.4, 1.45], [1.9, 2.35], [0.4, 1.45]], facecolor='#f3e8ff', edgecolor='#7e22ce', lw=2))
    ax1.plot([0.4, 3.4], [1.45, 1.45], '--', color='#7e22ce', lw=1.2)
    ax1.plot([1.9, 1.9], [0.55, 2.35], '--', color='#7e22ce', lw=1.2)
    ax1.text(1.9, 0.12, "Losango: (D · d) / 2", ha='center', fontsize=8.4, fontweight='bold', color='#6b21a8')

    # Círculo perfeito (aspect='equal') e Setor bem espaçado
    c = Circle((5.5, 1.45), 0.92, facecolor='#fee2e2', edgecolor='#dc2626', lw=2)
    ax1.add_patch(c)
    ax1.add_patch(Wedge((5.5, 1.45), 0.92, 0, 60, facecolor='#fca5a5', edgecolor='#991b1b', lw=1.6))
    ax1.plot([5.5, 6.42], [1.45, 1.45], color='#991b1b', lw=1.8)
    ax1.text(5.96, 1.22, "R", fontsize=8.4, fontweight='bold', color='#991b1b')
    ax1.text(9.4, 1.68, "Círculo:\nComp. C = 2πR\nÁrea A = πR²", ha='center', fontsize=8.7, fontweight='bold', color='#991b1b')
    ax1.text(9.4, 0.58, "Setor (θ°): regra de 3 com 360°!", ha='center', fontsize=8.1, color='#475569', fontweight='bold')

    # Painel 2: Pitágoras 3-4-5 e Semelhança
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.set_aspect('equal')
    ax2.axis('off')
    ax2.set_title("Pitágoras (3-4-5) & Semelhança (Sombra / Rampa)", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    ax2.add_patch(Polygon([[0.7, 3.4], [3.5, 3.4], [0.7, 5.5]], facecolor='#dbeafe', edgecolor='#1e40af', lw=2.2))
    ax2.add_patch(patches.Rectangle((0.7, 3.4), 0.35, 0.35, fill=False, edgecolor='#1e40af', lw=1.6))
    ax2.text(0.35, 4.45, "3", fontsize=10.5, fontweight='bold', color='#1e3a8a')
    ax2.text(2.1, 3.02, "4", fontsize=10.5, fontweight='bold', color='#1e3a8a')
    ax2.text(2.4, 4.65, "5 (Hip.)", fontsize=10, fontweight='bold', color='#dc2626')
    ax2.text(6.9, 4.5, "Trio Mágico (×k):\n3 - 4 - 5\n6 - 8 - 10\n5 - 12 - 13", ha='center', va='center',
             fontsize=8.7, fontweight='bold', color='#1e3a8a',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#eff6ff', edgecolor='#3b82f6'))

    ax2.plot([0.4, 9.6], [0.6, 0.6], color='#475569', lw=2)
    ax2.add_patch(Polygon([[1.1, 0.6], [4.5, 0.6], [1.1, 2.5]], facecolor='#dcfce7', edgecolor='#047857', lw=2))
    ax2.add_patch(Polygon([[5.7, 0.6], [7.4, 0.6], [5.7, 1.55]], facecolor='#fef3c7', edgecolor='#b45309', lw=2))
    ax2.text(0.75, 1.55, "H", fontsize=9.5, fontweight='bold', color='#065f46')
    ax2.text(2.8, 0.22, "Sombra S", ha='center', fontsize=8.6, fontweight='bold', color='#065f46')
    ax2.text(5.35, 1.05, "h", fontsize=9.5, fontweight='bold', color='#b45309')
    ax2.text(6.55, 0.22, "s", ha='center', fontsize=8.6, fontweight='bold', color='#b45309')
    ax2.text(8.45, 1.45, "H / S = h / s", ha='center', fontsize=9.3, fontweight='bold', color='#065f46',
             bbox=dict(boxstyle='round,pad=0.22', facecolor='#ecfdf5', edgecolor='#10b981'))

    save_fig(fig, "fig07_geometria_plana.pdf")


# ==============================================================================
# 8. GEOMETRIA ESPACIAL: RETOS vs PONTUDOS + PLANIFICAÇÃO DO CILINDRO
# ==============================================================================
def fig08_geometria_espacial():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 3.8), gridspec_kw={'width_ratios': [1.3, 0.9]})
    fig.patch.set_facecolor('white')

    ax1.set_xlim(0, 12.6)
    ax1.set_ylim(0, 5.8)
    ax1.axis('off')
    ax1.set_title("A Grande Regra dos Volumes (Sem Decorar 15 Fórmulas!)", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    # Grupo 1: Retos
    ax1.add_patch(FancyBboxPatch((0.2, 0.35), 4.2, 5.0, boxstyle="round,pad=0.1",
                                 facecolor='#eff6ff', edgecolor='#3b82f6', lw=1.8))
    ax1.text(2.3, 4.98, "TEM TETO = BASE", ha='center', fontsize=9.2, fontweight='bold', color='#1e40af')
    ax1.add_patch(patches.Rectangle((0.65, 2.05), 1.15, 1.85, facecolor='#93c5fd', edgecolor='#1e3a8a', lw=1.6))
    ax1.add_patch(Polygon([[0.65, 3.9], [1.05, 4.25], [2.2, 4.25], [1.8, 3.9]], facecolor='#bfdbfe', edgecolor='#1e3a8a', lw=1.4))
    ax1.add_patch(Polygon([[1.8, 2.05], [2.2, 2.4], [2.2, 4.25], [1.8, 3.9]], facecolor='#60a5fa', edgecolor='#1e3a8a', lw=1.4))
    ax1.add_patch(patches.Rectangle((2.65, 2.1), 1.25, 1.85, facecolor='#93c5fd', edgecolor='#1e3a8a', lw=1.6))
    ax1.add_patch(patches.Ellipse((3.27, 3.95), 1.25, 0.42, facecolor='#bfdbfe', edgecolor='#1e3a8a', lw=1.6))
    ax1.add_patch(patches.Ellipse((3.27, 2.1), 1.25, 0.42, facecolor='#93c5fd', edgecolor='#1e3a8a', lw=1.6))
    ax1.text(2.3, 1.25, "V = Área_base × h", ha='center', fontsize=9.5, fontweight='bold', color='#1e3a8a',
             bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='#3b82f6'))
    ax1.text(2.3, 0.65, "Cubo, Caixa, Prisma, Cilindro", ha='center', fontsize=7.9, color='#334155')

    # Grupo 2: Pontudos (caixa mais larga, texto confortável)
    ax1.add_patch(FancyBboxPatch((4.7, 0.35), 4.6, 5.0, boxstyle="round,pad=0.1",
                                 facecolor='#ecfdf5', edgecolor='#10b981', lw=1.8))
    ax1.text(7.0, 4.98, "AFUNILA NUM BICO (÷3)", ha='center', fontsize=9.0, fontweight='bold', color='#065f46')
    ax1.add_patch(Polygon([[5.15, 2.1], [6.35, 2.1], [5.75, 4.2]], facecolor='#6ee7b7', edgecolor='#065f46', lw=1.6))
    ax1.add_patch(Polygon([[6.35, 2.1], [6.65, 2.45], [5.75, 4.2]], facecolor='#34d399', edgecolor='#065f46', lw=1.6))
    ax1.add_patch(Polygon([[7.3, 2.15], [8.6, 2.15], [7.95, 4.2]], facecolor='#6ee7b7', edgecolor='#065f46', lw=1.6))
    ax1.add_patch(patches.Ellipse((7.95, 2.15), 1.3, 0.38, facecolor='#a7f3d0', edgecolor='#065f46', lw=1.6))
    ax1.text(7.0, 1.25, "V = (Área_base × h) / 3", ha='center', fontsize=9.2, fontweight='bold', color='#065f46',
             bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='#10b981'))
    ax1.text(7.0, 0.65, "Pirâmide e Cone (⅓ do reto!)", ha='center', fontsize=7.9, color='#334155')

    # Grupo 3: Esfera
    ax1.add_patch(FancyBboxPatch((9.6, 0.35), 2.8, 5.0, boxstyle="round,pad=0.1",
                                 facecolor='#fffbeb', edgecolor='#f59e0b', lw=1.8))
    ax1.text(11.0, 4.98, "ESFERA", ha='center', fontsize=9.2, fontweight='bold', color='#92400e')
    ax1.add_patch(Circle((11.0, 3.15), 0.9, facecolor='#fde68a', edgecolor='#b45309', lw=1.8))
    ax1.add_patch(patches.Ellipse((11.0, 3.15), 1.8, 0.5, fill=False, edgecolor='#b45309', lw=1.2, ls='--'))
    ax1.plot([11.0, 11.9], [3.15, 3.15], color='#dc2626', lw=1.8)
    ax1.text(11.45, 3.32, "R", fontsize=8.8, fontweight='bold', color='#dc2626')
    ax1.text(11.0, 1.45, "V = ⁴⁄₃ πR³", ha='center', fontsize=9.5, fontweight='bold', color='#92400e')
    ax1.text(11.0, 0.78, "A = 4πR²", ha='center', fontsize=9.0, fontweight='bold', color='#b45309')

    # Painel 2: Planificação do Cilindro (aspect='equal' para tampas redondas perfeitas!)
    ax2.set_xlim(0, 9.2)
    ax2.set_ylim(0, 6.2)
    ax2.set_aspect('equal')
    ax2.axis('off')
    ax2.set_title("Planificação da Lata (Cilindro Aberto)", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    ax2.add_patch(Circle((4.5, 5.05), 0.75, facecolor='#dbeafe', edgecolor='#1d4ed8', lw=1.8))
    ax2.text(4.5, 5.05, "πR²", ha='center', va='center', fontsize=8.8, fontweight='bold', color='#1e3a8a')
    ax2.add_patch(patches.Rectangle((1.2, 2.0), 6.6, 1.95, facecolor='#fef3c7', edgecolor='#b45309', lw=2))
    ax2.text(4.5, 2.98, "Rótulo = Retângulo\nLargura = 2πR   |   Altura = h", ha='center', va='center',
             fontsize=8.9, fontweight='bold', color='#92400e')
    ax2.text(4.5, 4.12, "◄───── 2πR (volta do círculo!) ─────►", ha='center', fontsize=8.0, fontweight='bold', color='#dc2626')
    ax2.text(8.15, 2.95, "h", fontsize=10, fontweight='bold', color='#92400e')
    ax2.add_patch(Circle((4.5, 0.95), 0.75, facecolor='#dbeafe', edgecolor='#1d4ed8', lw=1.8))
    ax2.text(4.5, 0.95, "πR²", ha='center', va='center', fontsize=8.8, fontweight='bold', color='#1e3a8a')

    save_fig(fig, "fig08_geometria_espacial.pdf")


# ==============================================================================
# 9. TRIGONOMETRIA (SOH-CAH-TOA + ONDA) & ANALÍTICA (DISTÂNCIA + CÍRCULO)
# ==============================================================================
def fig09_trigonometria():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 3.6), gridspec_kw={'width_ratios': [1.1, 1.0]})
    fig.patch.set_facecolor('white')

    ax1.set_xlim(0, 10.6)
    ax1.set_ylim(0, 6.2)
    ax1.axis('off')
    ax1.set_title("Trigonometria: SOH-CAH-TOA & Função Senoidal", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    ax1.add_patch(Polygon([[0.4, 3.25], [3.8, 3.25], [3.8, 5.35]], facecolor='#dbeafe', edgecolor='#1e40af', lw=2))
    ax1.add_patch(patches.Rectangle((3.5, 3.25), 0.3, 0.3, fill=False, edgecolor='#1e40af', lw=1.5))
    ax1.add_patch(Arc((0.4, 3.25), 1.3, 1.3, theta1=0, theta2=31.7, color='#dc2626', lw=2))
    ax1.text(1.3, 3.48, "θ", fontsize=11, fontweight='bold', color='#dc2626')
    ax1.text(2.1, 2.85, "Cateto Adjacente (CA)", ha='center', fontsize=8.1, fontweight='bold', color='#1e3a8a')
    ax1.text(3.98, 4.3, "Cateto\nOposto\n(CO)", va='center', fontsize=8.1, fontweight='bold', color='#065f46')
    ax1.text(1.85, 4.55, "Hipotenusa", rotation=31, ha='center', fontsize=8.3, fontweight='bold', color='#991b1b')

    ax1.text(8.05, 4.35, "SOH: sen θ = CO / Hip\nCAH: cos θ = CA / Hip\nTOA: tan θ = CO / CA",
             ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1e293b',
             bbox=dict(boxstyle='round,pad=0.3', facecolor='#eff6ff', edgecolor='#3b82f6'))

    tt = np.linspace(0, 2 * np.pi, 200)
    xx = 0.6 + (tt / (2 * np.pi)) * 4.5
    yy = 1.35 + 0.72 * np.sin(tt)
    ax1.axhline(1.35, xmin=0.05, xmax=0.50, color='#94a3b8', ls='--', lw=1.2)
    ax1.plot(xx, yy, color='#7c3aed', lw=2.4)
    ax1.text(5.7, 1.35, "f(t) = A + B·sen(c·t)\nMáx = A + |B|   |   Mín = A − |B|\nPeríodo = 2π / |c|",
             va='center', fontsize=8.3, fontweight='bold', color='#5b21b6',
             bbox=dict(boxstyle='round,pad=0.26', facecolor='#f5f3ff', edgecolor='#8b5cf6'))

    # Painel 2: Geometria Analítica (Distância = Pitágoras + Circunferência)
    ax2.set_xlim(-1, 8.5)
    ax2.set_ylim(-1, 6.2)
    ax2.set_aspect('equal')
    ax2.grid(True, linestyle=':', alpha=0.5)
    ax2.axhline(0, color='#64748b', lw=1)
    ax2.axvline(0, color='#64748b', lw=1)
    ax2.set_title("Analítica: Distância (Pitágoras) & Antena", fontsize=10.1, fontweight='bold', color='#065f46')

    # Triângulo de distância P(1,1) -> Q(4,5)
    ax2.plot([1, 4], [1, 1], '--', color='#059669', lw=1.8)
    ax2.plot([4, 4], [1, 5], '--', color='#059669', lw=1.8)
    ax2.plot([1, 4], [1, 5], color='#dc2626', lw=2.5)
    ax2.plot([1, 4], [1, 5], 'o', color='#1d4ed8', markersize=6)
    ax2.text(0.85, 0.55, "P(1,1)", fontsize=8.2, fontweight='bold', color='#1e3a8a')
    ax2.text(3.8, 5.25, "Q(4,5)", fontsize=8.2, fontweight='bold', color='#1e3a8a')
    ax2.text(2.5, 0.48, "Δx=3", ha='center', fontsize=8.1, fontweight='bold', color='#065f46')
    ax2.text(3.85, 3.0, "Δy=4", ha='right', va='center', fontsize=8.1, fontweight='bold', color='#065f46')
    ax2.text(2.15, 3.3, "d=5", rotation=53, fontsize=8.8, fontweight='bold', color='#dc2626')

    # Circunferência (6.3, 3.0), R = 1.6
    circ = Circle((6.4, 3.0), 1.65, facecolor='#fef3c7', alpha=0.55, edgecolor='#d97706', lw=2)
    ax2.add_patch(circ)
    ax2.plot(6.4, 3.0, 'o', color='#b45309', markersize=5)
    ax2.plot([6.4, 8.05], [3.0, 3.0], color='#b45309', lw=1.8)
    ax2.text(7.22, 3.2, "R", ha='center', fontsize=8.5, fontweight='bold', color='#92400e')
    ax2.text(6.4, 0.72, "(x−x₀)²+(y−y₀)² = R²", ha='center', fontsize=8.2, fontweight='bold', color='#92400e',
             bbox=dict(boxstyle='round,pad=0.18', facecolor='#fffbeb', edgecolor='#f59e0b'))

    save_fig(fig, "fig09_trigonometria.pdf")


# ==============================================================================
# 10. COMBINATÓRIA (ORDEM IMPORTA?) + PROBABILIDADE (OU vs E / COMPLEMENTAR)
# ==============================================================================
def fig10_combinatoria():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 3.6), gridspec_kw={'width_ratios': [1.1, 1.0]})
    fig.patch.set_facecolor('white')

    ax1.set_xlim(0, 10.4)
    ax1.set_ylim(0, 6.2)
    ax1.axis('off')
    ax1.set_title("Combinatória sem Dúvida: Arranjo vs. Combinação", fontsize=10.1, fontweight='bold', color='#065f46')

    ax1.add_patch(FancyBboxPatch((1.35, 4.55), 7.7, 1.15, boxstyle="round,pad=0.1",
                                 facecolor='#fef3c7', edgecolor='#d97706', lw=2))
    ax1.text(5.2, 5.12, "Se eu TROCAR A ORDEM dos escolhidos,\nmuda o resultado?", ha='center', va='center',
             fontsize=9.0, fontweight='bold', color='#92400e')

    ax1.annotate("", xy=(2.45, 3.65), xytext=(3.8, 4.5), arrowprops=dict(arrowstyle='->', lw=2.2, color='#dc2626'))
    ax1.text(2.55, 4.15, "SIM", fontsize=9.5, fontweight='bold', color='#dc2626')
    ax1.add_patch(FancyBboxPatch((0.2, 0.45), 4.6, 3.15, boxstyle="round,pad=0.1",
                                 facecolor='#fef2f2', edgecolor='#ef4444', lw=1.8))
    ax1.text(2.5, 3.15, "ARRANJO / PFC", ha='center', fontsize=9.5, fontweight='bold', color='#991b1b')
    ax1.text(2.5, 2.35, "Ex.: Pódio (1º, 2º, 3º),\nsenha, placa, fila", ha='center', fontsize=8.4, color='#1e293b')
    ax1.text(2.5, 1.20, "Multiplica as vagas!\nEx.: 5 × 4 × 3 = 60", ha='center', fontsize=8.9, fontweight='bold', color='#991b1b')

    ax1.annotate("", xy=(7.95, 3.65), xytext=(6.6, 4.5), arrowprops=dict(arrowstyle='->', lw=2.2, color='#059669'))
    ax1.text(7.4, 4.15, "NÃO", fontsize=9.5, fontweight='bold', color='#059669')
    ax1.add_patch(FancyBboxPatch((5.6, 0.45), 4.6, 3.15, boxstyle="round,pad=0.1",
                                 facecolor='#ecfdf5', edgecolor='#10b981', lw=1.8))
    ax1.text(7.9, 3.15, "COMBINAÇÃO", ha='center', fontsize=9.5, fontweight='bold', color='#065f46')
    ax1.text(7.9, 2.35, "Ex.: Dupla, comissão,\napertar mãos, time", ha='center', fontsize=8.4, color='#1e293b')
    ax1.text(7.9, 1.20, "Divide pelos repetidos!\nC(n,p) = (n × …) / p!", ha='center', fontsize=8.9, fontweight='bold', color='#065f46')

    # Painel 2: Regras de Probabilidade
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.axis('off')
    ax2.set_title("As 3 Chaves da Probabilidade no ENEM", fontsize=10.1, fontweight='bold', color='#1e3a8a')

    cards = [
        (4.15, "Regra do 'E' (acontecer A e depois B)", "MULTIPLICA: P(A) × P(B)\n(Cuidado: SEM reposição diminui o total!)", "#eff6ff", "#3b82f6", "#1e3a8a"),
        (2.30, "Regra do 'OU' (acontecer A ou B)", "SOMA: P(A) + P(B) − P(A e B)\n(Tira a interseção se puderem ocorrer juntos)", "#f5f3ff", "#8b5cf6", "#5b21b6"),
        (0.45, "Atalho 'Pelo Menos 1'", "1 − P(NENHUM)\n(Mais rápido que somar todos os casos!)", "#fffbeb", "#f59e0b", "#92400e"),
    ]
    for cy, titulo, sub, bg, bd, fg in cards:
        ax2.add_patch(FancyBboxPatch((0.25, cy), 9.5, 1.5, boxstyle="round,pad=0.08",
                                     facecolor=bg, edgecolor=bd, lw=1.8))
        ax2.text(5.0, cy + 1.15, titulo, ha='center', fontsize=9.1, fontweight='bold', color=fg)
        ax2.text(5.0, cy + 0.48, sub, ha='center', va='center', fontsize=8.1, fontweight='bold', color='#1e293b')

    save_fig(fig, "fig10_combinatoria.pdf")


if __name__ == "__main__":
    fig01_escala_proporcao()
    fig02_estatistica()
    fig03_unidades_venn()
    fig04_funcao_afim()
    fig05_funcao_quadratica()
    fig06_exp_papg()
    fig07_geometria_plana()
    fig08_geometria_espacial()
    fig09_trigonometria()
    fig10_combinatoria()
    print("Todas as 10 figuras vetoriais foram geradas com sucesso!")
