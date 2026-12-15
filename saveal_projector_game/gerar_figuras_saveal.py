#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera todas as figuras vetoriais (PDF Type 42) para o Roteiro de Aulão SAVEAL
e para os Simulados SAVEAL do 4º e 5º Ano (Município de Belém - AL / Prof. Robert).
"""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path

matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "figuras_saveal")
os.makedirs(OUT_DIR, exist_ok=True)


def fig_roteiro_porcentagem():
    fig, axes = plt.subplots(1, 3, figsize=(11.5, 2.3), dpi=300)
    fig.patch.set_facecolor('white')

    # 100%
    ax = axes[0]
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1.8)
    ax.axis('off')
    for i in range(4):
        rect = patches.Rectangle((i * 0.95 + 0.1, 0.55), 0.9, 0.7, facecolor='#3b82f6', edgecolor='#1e3a8a', lw=2)
        ax.add_patch(rect)
        ax.text(i * 0.95 + 0.55, 0.9, "25%", color='white', fontweight='bold', ha='center', va='center', fontsize=10)
    ax.text(2.0, 1.5, "100% = TUDO (Inteiro)", color='#1e3a8a', fontweight='bold', ha='center', fontsize=11)
    ax.text(2.0, 0.2, "4 partes de 4 (Não divide!)", color='#334155', ha='center', fontsize=9.5)

    # 50%
    ax = axes[1]
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1.8)
    ax.axis('off')
    for i in range(4):
        fill = '#10b981' if i < 2 else '#f1f5f9'
        tcol = 'white' if i < 2 else '#64748b'
        rect = patches.Rectangle((i * 0.95 + 0.1, 0.55), 0.9, 0.7, facecolor=fill, edgecolor='#065f46', lw=2)
        ax.add_patch(rect)
        ax.text(i * 0.95 + 0.55, 0.9, "25%", color=tcol, fontweight='bold', ha='center', va='center', fontsize=10)
    ax.text(2.0, 1.5, "50% = METADE (÷ 2)", color='#065f46', fontweight='bold', ha='center', fontsize=11)
    ax.text(2.0, 0.2, "Ex.: 50% de 80 = 80 ÷ 2 = 40", color='#065f46', fontweight='bold', ha='center', fontsize=9.5)

    # 25%
    ax = axes[2]
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1.8)
    ax.axis('off')
    for i in range(4):
        fill = '#f59e0b' if i < 1 else '#f1f5f9'
        tcol = 'white' if i < 1 else '#64748b'
        rect = patches.Rectangle((i * 0.95 + 0.1, 0.55), 0.9, 0.7, facecolor=fill, edgecolor='#92400e', lw=2)
        ax.add_patch(rect)
        ax.text(i * 0.95 + 0.55, 0.9, "25%", color=tcol, fontweight='bold', ha='center', va='center', fontsize=10)
    ax.text(2.0, 1.5, "25% = UM QUARTO (÷ 4)", color='#92400e', fontweight='bold', ha='center', fontsize=11)
    ax.text(2.0, 0.2, "Metade da metade! 80 ÷ 4 = 20", color='#92400e', fontweight='bold', ha='center', fontsize=9.5)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig_roteiro_porcentagem.pdf"), bbox_inches='tight')
    plt.close(fig)


def fig_roteiro_malha():
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.0), dpi=300)
    fig.patch.set_facecolor('white')

    # Esquerda: Retângulo 4x2 mostrando Perímetro vs Área
    ax = axes[0]
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    for x in range(7):
        ax.plot([x, x], [0, 4], color='#cbd5e1', lw=0.8)
    for y in range(5):
        ax.plot([0, 6], [y, y], color='#cbd5e1', lw=0.8)

    rect = patches.Rectangle((1, 1), 4, 2, facecolor='#dbeafe', edgecolor='#dc2626', lw=3.2, zorder=3)
    ax.add_patch(rect)
    for x in range(1, 5):
        for y in range(1, 3):
            r = patches.Rectangle((x, y), 1, 1, facecolor='none', edgecolor='#1e40af', lw=1.2, zorder=4)
            ax.add_patch(r)
    cnt = 1
    for y in [2, 1]:
        for x in range(1, 5):
            ax.text(x + 0.5, y + 0.5, str(cnt), color='#1e3a8a', fontweight='bold', ha='center', va='center', fontsize=11, zorder=5)
            cnt += 1
    ax.text(3, 3.35, "Contorno (Cerca) = 4+2+4+2 = 12 lados (PERÍMETRO)", color='#dc2626', fontweight='bold', ha='center', fontsize=8.8)
    ax.text(3, 0.35, "Interior (Piso) = 8 quadradinhos (ÁREA)", color='#1e3a8a', fontweight='bold', ha='center', fontsize=9.2)

    # Direita: Figura com metades (triângulos)
    ax = axes[1]
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    for x in range(7):
        ax.plot([x, x], [0, 4], color='#cbd5e1', lw=0.8)
    for y in range(5):
        ax.plot([0, 6], [y, y], color='#cbd5e1', lw=0.8)

    # Trapézio: 3 quadrados inteiros na base + 2 metades nas pontas
    poly_pts = [(1, 1), (5, 1), (4, 3), (2, 3)]
    poly = patches.Polygon(poly_pts, closed=True, facecolor='#dcfce7', edgecolor='#047857', lw=2.8, zorder=3)
    ax.add_patch(poly)
    for x in range(1, 6):
        ax.plot([x, x], [1, 3], color='#047857', lw=0.9, ls='--', zorder=4)
    ax.plot([1, 5], [2, 2], color='#047857', lw=0.9, ls='--', zorder=4)

    ax.text(3, 3.35, "Dica das Metades (Triângulos):", color='#065f46', fontweight='bold', ha='center', fontsize=9.5)
    ax.text(3, 0.35, "2 metades = 1 quadradinho inteiro! (Área = 6)", color='#065f46', fontweight='bold', ha='center', fontsize=9.0)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig_roteiro_malha.pdf"), bbox_inches='tight')
    plt.close(fig)


def draw_grid_polygon(filename, grid_w, grid_h, cells, title_text="", scale_label="1 m", fill_color="#bfdbfe", edge_color="#1d4ed8", triangles=None):
    fig, ax = plt.subplots(figsize=(4.6, 3.3), dpi=300)
    fig.patch.set_facecolor('white')
    ax.set_xlim(-0.2, grid_w + 1.2)
    ax.set_ylim(-0.6, grid_h + 0.6)
    ax.set_aspect('equal')
    ax.axis('off')

    for x in range(grid_w + 1):
        ax.plot([x, x], [0, grid_h], color='#94a3b8', lw=0.8, ls='-')
    for y in range(grid_h + 1):
        ax.plot([0, grid_w], [y, y], color='#94a3b8', lw=0.8, ls='-')

    for (cx, cy) in cells:
        r = patches.Rectangle((cx, cy), 1, 1, facecolor=fill_color, edgecolor=edge_color, lw=1.8, zorder=3)
        ax.add_patch(r)

    if triangles:
        for tri in triangles:
            p = patches.Polygon(tri, closed=True, facecolor=fill_color, edgecolor=edge_color, lw=1.8, zorder=3)
            ax.add_patch(p)

    # Legenda de 1 quadradinho ao lado
    ref_x = grid_w + 0.25
    ref_y = grid_h - 1.2
    ref_r = patches.Rectangle((ref_x, ref_y), 0.7, 0.7, facecolor='#f8fafc', edgecolor='#334155', lw=1.5)
    ax.add_patch(ref_r)
    ax.text(ref_x + 0.35, ref_y - 0.25, f"Lado =\n{scale_label}", ha='center', va='top', fontsize=8.5, fontweight='bold', color='#1e293b')

    if title_text:
        ax.text(grid_w / 2.0, grid_h + 0.22, title_text, ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0f172a')

    plt.tight_layout(pad=0.15)
    plt.savefig(os.path.join(OUT_DIR, filename), bbox_inches='tight')
    plt.close(fig)


def fig_4ano_questoes():
    # Q01: Barra com 8 partes iguais (2 pintadas = 25% ou 4 pintadas = 50%)
    fig, ax = plt.subplots(figsize=(5.2, 1.5), dpi=300)
    ax.set_xlim(0, 8.4)
    ax.set_ylim(0, 1.6)
    ax.axis('off')
    for i in range(8):
        fc = '#f59e0b' if i < 2 else '#ffffff'
        r = patches.Rectangle((0.2 + i * 1.0, 0.35), 1.0, 0.75, facecolor=fc, edgecolor='#1e293b', lw=1.8)
        ax.add_patch(r)
    ax.text(4.2, 1.32, "Barra de chocolate dividida em 8 pedaços iguais (2 pintados)", ha='center', fontsize=9.5, fontweight='bold', color='#1e293b')
    plt.tight_layout(pad=0.1)
    plt.savefig(os.path.join(OUT_DIR, "fig_4ano_q01_porcentagem.pdf"), bbox_inches='tight')
    plt.close(fig)

    # Q09: Reta numérica de 0 a 3 com seta em 1,7
    fig, ax = plt.subplots(figsize=(5.8, 1.45), dpi=300)
    ax.set_xlim(-0.2, 3.2)
    ax.set_ylim(-0.5, 1.1)
    ax.axis('off')
    ax.plot([-0.1, 3.1], [0.2, 0.2], color='#0f172a', lw=2.0)
    for i in range(31):
        x = i * 0.1
        if i % 10 == 0:
            ax.plot([x, x], [0.02, 0.38], color='#0f172a', lw=2.2)
            ax.text(x, -0.25, str(i // 10), ha='center', va='center', fontsize=11, fontweight='bold', color='#0f172a')
        elif i % 5 == 0:
            ax.plot([x, x], [0.08, 0.32], color='#334155', lw=1.5)
        else:
            ax.plot([x, x], [0.12, 0.28], color='#475569', lw=1.0)
    # Destacar P em 1,7
    px = 1.7
    ax.annotate("P", xy=(px, 0.32), xytext=(px, 0.82),
                ha='center', va='center', fontsize=12, fontweight='bold', color='#dc2626',
                arrowprops=dict(facecolor='#dc2626', edgecolor='#dc2626', width=2.5, headwidth=8, headlength=7))
    plt.tight_layout(pad=0.1)
    plt.savefig(os.path.join(OUT_DIR, "fig_4ano_q09_reta_decimal.pdf"), bbox_inches='tight')
    plt.close(fig)

    # Q13: Horta em formato retangular 5x3 na malha (Perímetro = 16 m)
    cells_q13 = [(x, y) for x in range(1, 6) for y in range(1, 4)]
    draw_grid_polygon("fig_4ano_q13_perimetro_malha.pdf", 7, 5, cells_q13,
                      title_text="Horta Escolar na Malha Quadriculada", scale_label="1 m",
                      fill_color="#bbf7d0", edge_color="#15803d")

    # Q14: Piso em formato de "L" com 10 quadradinhos (Área = 10 m²)
    cells_q14 = [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1),
                 (1, 2), (2, 2), (1, 3), (2, 3)]
    draw_grid_polygon("fig_4ano_q14_area_malha.pdf", 7, 5, cells_q14,
                      title_text="Piso da Sala na Malha Quadriculada", scale_label="1 m",
                      fill_color="#bfdbfe", edge_color="#1d4ed8")

    # Q16: Figura de barquinho/telhado com quadrados inteiros (6) + 4 metades (= 2 inteiros) -> Total = 8
    cells_q16 = [(2, 1), (3, 1), (4, 1), (2, 2), (3, 2), (4, 2)]
    tris_q16 = [
        [(1, 2), (2, 2), (2, 1)],
        [(5, 2), (4, 2), (4, 1)],
        [(2, 2), (3, 2), (3, 3)],
        [(4, 2), (3, 2), (3, 3)]
    ]
    draw_grid_polygon("fig_4ano_q16_area_triangulos.pdf", 6, 4, cells_q16,
                      title_text="Desenho na Malha Quadriculada", scale_label="1 cm",
                      fill_color="#fde68a", edge_color="#b45309", triangles=tris_q16)


def fig_5ano_questoes():
    # Q01: Pátio em L na malha onde cada quadradinho tem lado = 2 m
    # Células: um bloco 4x2 mais 2 quadradinhos em cima (contorno = 14 lados de quadradinho -> 14 x 2 m = 28 m)
    cells_5q01 = [(1, 1), (2, 1), (3, 1), (4, 1),
                  (1, 2), (2, 2), (3, 2), (4, 2),
                  (1, 3), (2, 3)]
    draw_grid_polygon("fig_5ano_q01_perimetro_malha.pdf", 6, 4, cells_5q01,
                      title_text="Jardim da Praça (Atenção: Lado = 2 m)", scale_label="2 m",
                      fill_color="#ddd6fe", edge_color="#6d28d9")

    # Q03: Figura em T na malha (Área = 9 quadradinhos inteiros + 2 metades = 10 cm²)
    cells_5q03 = [(1, 3), (2, 3), (3, 3), (4, 3), (5, 3),
                  (3, 2), (3, 1), (2, 2), (4, 2)]
    tris_5q03 = [
        [(2, 2), (2, 1), (3, 1)],
        [(4, 2), (4, 1), (3, 1)]
    ]
    draw_grid_polygon("fig_5ano_q03_area_malha.pdf", 6, 4, cells_5q03,
                      title_text="Figura Pintada na Malha (1 quadradinho = 1 cm²)", scale_label="1 cm",
                      fill_color="#fbcfe8", edge_color="#be185d", triangles=tris_5q03)

    # Q17: 4 Polígonos numerados I, II, III, IV
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.0), dpi=300)
    fig.patch.set_facecolor('white')
    specs = [
        ("I", 5, "#bae6fd", "#0369a1"),
        ("II", 6, "#bbf7d0", "#15803d"),
        ("III", 8, "#fde68a", "#b45309"),
        ("IV", 4, "#e9d5ff", "#7e22ce")
    ]
    for ax, (lbl, n_sides, fc, ec) in zip(axes, specs):
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.4, 1.3)
        ax.set_aspect('equal')
        ax.axis('off')
        angles = np.linspace(0, 2 * np.pi, n_sides, endpoint=False) + np.pi / 2
        if n_sides == 4:
            pts = [(-0.9, -0.7), (0.9, -0.7), (0.55, 0.7), (-0.55, 0.7)]
        else:
            pts = [(np.cos(a), np.sin(a)) for a in angles]
        poly = patches.Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, lw=2.2)
        ax.add_patch(poly)
        ax.text(0, -1.22, f"Figura {lbl}", ha='center', va='center', fontweight='bold', fontsize=10, color='#0f172a')
    plt.tight_layout(pad=0.2)
    plt.savefig(os.path.join(OUT_DIR, "fig_5ano_q17_poligonos.pdf"), bbox_inches='tight')
    plt.close(fig)

    # Q18: Pirâmide de base quadrada e Prisma de base triangular em 3D
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 2.4), dpi=300)
    fig.patch.set_facecolor('white')

    # Sólido A: Pirâmide de base quadrada
    ax = axes[0]
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.2, 1.5)
    ax.set_aspect('equal')
    ax.axis('off')
    A = (-1.0, -0.7)
    B = (0.6, -0.7)
    C = (1.1, -0.2)
    D = (-0.5, -0.2)
    V = (0.05, 1.15)
    # Faces visíveis
    ax.add_patch(patches.Polygon([A, B, V], closed=True, facecolor='#fef3c7', alpha=0.85, edgecolor='none'))
    ax.add_patch(patches.Polygon([B, C, V], closed=True, facecolor='#fde68a', alpha=0.85, edgecolor='none'))
    # Arestas visíveis
    for p1, p2 in [(A, B), (B, C), (A, V), (B, V), (C, V)]:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#92400e', lw=2.2)
    # Arestas tracejadas
    for p1, p2 in [(A, D), (D, C), (D, V)]:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#92400e', lw=1.5, ls='--')
    for p in [A, B, C, D, V]:
        ax.plot(p[0], p[1], 'o', color='#dc2626', markersize=5)
    ax.text(0, -1.05, "Sólido I: Pirâmide de Base Quadrada", ha='center', fontweight='bold', fontsize=9.2, color='#0f172a')

    # Sólido B: Prisma de base pentagonal / ou Bloco Retangular (Caixa)
    ax = axes[1]
    ax.set_xlim(-1.5, 1.6)
    ax.set_ylim(-1.2, 1.5)
    ax.set_aspect('equal')
    ax.axis('off')
    # Prisma de base triangular (barraca)
    T1 = (-1.1, -0.6)
    T2 = (0.3, -0.6)
    T3 = (-0.4, 0.5)
    dx, dy = 0.7, 0.45
    U1 = (T1[0] + dx, T1[1] + dy)
    U2 = (T2[0] + dx, T2[1] + dy)
    U3 = (T3[0] + dx, T3[1] + dy)
    ax.add_patch(patches.Polygon([T1, T2, T3], closed=True, facecolor='#dbeafe', alpha=0.88, edgecolor='none'))
    ax.add_patch(patches.Polygon([T2, U2, U3, T3], closed=True, facecolor='#bfdbfe', alpha=0.88, edgecolor='none'))
    for p1, p2 in [(T1, T2), (T2, T3), (T3, T1), (T2, U2), (T3, U3), (U2, U3)]:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#1e3a8a', lw=2.2)
    for p1, p2 in [(T1, U1), (U1, U2), (U1, U3)]:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#1e3a8a', lw=1.5, ls='--')
    for p in [T1, T2, T3, U1, U2, U3]:
        ax.plot(p[0], p[1], 'o', color='#dc2626', markersize=5)
    ax.text(0.05, -1.05, "Sólido II: Prisma de Base Triangular", ha='center', fontweight='bold', fontsize=9.2, color='#0f172a')

    plt.tight_layout(pad=0.2)
    plt.savefig(os.path.join(OUT_DIR, "fig_5ano_q18_piramide_prisma.pdf"), bbox_inches='tight')
    plt.close(fig)

    # Q19: Planificação de uma Pirâmide de Base Quadrada (1 quadrado central + 4 triângulos nas bordas)
    fig, ax = plt.subplots(figsize=(3.6, 2.8), dpi=300)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)
    ax.set_aspect('equal')
    ax.axis('off')
    sq = patches.Rectangle((-0.6, -0.6), 1.2, 1.2, facecolor='#e0e7ff', edgecolor='#1e3a8a', lw=2)
    ax.add_patch(sq)
    tris = [
        [(-0.6, 0.6), (0.6, 0.6), (0, 1.8)],
        [(-0.6, -0.6), (0.6, -0.6), (0, -1.8)],
        [(0.6, -0.6), (0.6, 0.6), (1.8, 0)],
        [(-0.6, -0.6), (-0.6, 0.6), (-1.8, 0)]
    ]
    for t in tris:
        ax.add_patch(patches.Polygon(t, closed=True, facecolor='#c7d2fe', edgecolor='#1e3a8a', lw=2))
    ax.text(0, -2.08, "Molde (Planificação) para Montar o Sólido", ha='center', fontweight='bold', fontsize=8.8, color='#0f172a')
    plt.tight_layout(pad=0.1)
    plt.savefig(os.path.join(OUT_DIR, "fig_5ano_q19_planificacao.pdf"), bbox_inches='tight')
    plt.close(fig)


if __name__ == "__main__":
    fig_roteiro_porcentagem()
    fig_roteiro_malha()
    fig_4ano_questoes()
    fig_5ano_questoes()
    print("Todas as figuras vetoriais SAVEAL foram geradas com sucesso em:", OUT_DIR)
