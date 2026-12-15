#!/usr/bin/env python3
"""
Gerador do Quiz Interativo Offline ("Prática Rápida ENEM Matemática")
Sincronizado 1-a-1 com os 12 Módulos (M01 a M12) do PDF Resumao_Matematica_ENEM.pdf.
Contém 60 questões rápidas estilo ENEM (5 por módulo), SVG vetoriais embutidos,
verificação matemática automática e HTML5 responsivo para tablet/PC.
"""

import html
import json
import os
from pathlib import Path

OUT_PATH = Path(__file__).resolve().parent / "output" / "Pratica_Rapida_ENEM_Matematica.html"

MODULES = [
    {"id": "M01", "name": "Base Zero & Contas", "sub": "Sinais, frações, decimais, potências e equações", "pdf": "Págs. 4–5", "color": "#0F3460"},
    {"id": "M02", "name": "Proporção, Regra de 3 & Escala", "sub": "Divisão proporcional, direta/inversa e áreas k²", "pdf": "Pág. 6", "color": "#1D4ED8"},
    {"id": "M03", "name": "Porcentagem & Juros", "sub": "Cálculo mental, fator (1±i), variação e compostos", "pdf": "Págs. 7–8", "color": "#047857"},
    {"id": "M04", "name": "Gráficos & Estatística", "sub": "Leitura de eixos, média ponderada, mediana e desvio", "pdf": "Págs. 9–10", "color": "#0F766E"},
    {"id": "M05", "name": "Conjuntos & Unidades", "sub": "Diagrama de Venn, litros (m³/cm³), horas e km/h", "pdf": "Pág. 11", "color": "#0369A1"},
    {"id": "M06", "name": "Função do 1º Grau & Sistemas", "sub": "Reta ax+b, ponto de equilíbrio e sistemas 2×2", "pdf": "Pág. 12", "color": "#4338CA"},
    {"id": "M07", "name": "Função do 2º Grau & Vértice", "sub": "Parábolas, máximo/mínimo (xv vs yv) e receita", "pdf": "Págs. 13–14", "color": "#6D28D9"},
    {"id": "M08", "name": "PA, PG, Exponencial & Log", "sub": "Termo geral, soma, meia-vida e tombo no log", "pdf": "Págs. 14–15", "color": "#9333EA"},
    {"id": "M09", "name": "Geometria Plana", "sub": "Pitágoras, semelhança, calçada, círculo e hexágono", "pdf": "Págs. 16–17", "color": "#B45309"},
    {"id": "M10", "name": "Geometria Espacial", "sub": "Cilindro, cone (÷3), esfera, planificação e vistas", "pdf": "Pág. 18", "color": "#C2410C"},
    {"id": "M11", "name": "Trigonometria & Analítica", "sub": "SOH-CAH-TOA, ondas periódicas, distância e antena", "pdf": "Págs. 19–20", "color": "#BE123C"},
    {"id": "M12", "name": "Combinatória & Probabilidade", "sub": "PFC, arranjo vs combinação, condicional e pelo menos 1", "pdf": "Págs. 21–22", "color": "#1E293B"},
]


def frac(num, den):
    """Renderiza fração empilhada limpa em HTML."""
    return (
        f'<span class="frac"><span class="num">{num}</span>'
        f'<span class="den">{den}</span></span>'
    )


# ==============================================================================
# GERADORES SVG VETORIAIS (sem dependências externas)
# ==============================================================================

def svg_tanque():
    return """<svg viewBox="0 0 360 135" class="q-svg" aria-label="Reservatório com 3/4 preenchidos">
  <rect x="20" y="18" width="120" height="98" rx="8" fill="#F1F5F9" stroke="#0F3460" stroke-width="2.5"/>
  <rect x="23" y="44" width="114" height="69" rx="5" fill="#38BDF8" opacity="0.75"/>
  <line x1="18" y1="43" x2="142" y2="43" stroke="#0284C7" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="80" y="83" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">Início: 3/4</text>
  <text x="80" y="130" text-anchor="middle" font-size="11" fill="#475569">Reservatório</text>
  <path d="M 155 68 L 220 68" stroke="#DC2626" stroke-width="3" fill="none"/>
  <polygon points="220,62 232,68 220,74" fill="#DC2626"/>
  <rect x="160" y="34" width="180" height="24" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="250" y="50" text-anchor="middle" font-size="12" font-weight="bold" fill="#B91C1C">Consumo: 1/3 da capacidade total</text>
  <rect x="242" y="64" width="98" height="38" rx="6" fill="#EFF6FF" stroke="#93C5FD"/>
  <text x="291" y="88" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E3A8A">Restou: ?</text>
</svg>"""


def svg_escala_mapa():
    return """<svg viewBox="0 0 360 110" class="q-svg" aria-label="Mapa com distância de 8 cm e escala 1:250000">
  <rect x="10" y="10" width="340" height="90" rx="8" fill="#FFFBEB" stroke="#D97706" stroke-width="1.8"/>
  <text x="180" y="29" text-anchor="middle" font-size="12" font-weight="bold" fill="#92400E">MAPA TURÍSTICO — ESCALA 1 : 250 000</text>
  <circle cx="65" cy="64" r="6" fill="#0F3460"/>
  <circle cx="295" cy="64" r="6" fill="#0F3460"/>
  <line x1="65" y1="64" x2="295" y2="64" stroke="#DC2626" stroke-width="3" stroke-dasharray="7,4"/>
  <text x="65" y="88" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F3460">Cachoeira A</text>
  <text x="295" y="88" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F3460">Cachoeira B</text>
  <rect x="148" y="49" width="64" height="22" rx="4" fill="#FFFFFF" stroke="#DC2626"/>
  <text x="180" y="64" text-anchor="middle" font-size="13" font-weight="bold" fill="#DC2626">8 cm</text>
</svg>"""


def svg_energia_barras():
    return """<svg viewBox="0 0 320 140" class="q-svg" aria-label="Conta de energia março R$ 200 e abril R$ 250">
  <line x1="45" y1="110" x2="290" y2="110" stroke="#334155" stroke-width="2"/>
  <line x1="45" y1="18" x2="45" y2="110" stroke="#334155" stroke-width="2"/>
  <rect x="85" y="46" width="55" height="64" rx="4" fill="#3B82F6"/>
  <text x="112" y="40" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E3A8A">R$ 200</text>
  <text x="112" y="126" text-anchor="middle" font-size="12" fill="#334155">Março</text>
  <rect x="195" y="30" width="55" height="80" rx="4" fill="#10B981"/>
  <text x="222" y="24" text-anchor="middle" font-size="12" font-weight="bold" fill="#065F46">R$ 250</text>
  <text x="222" y="126" text-anchor="middle" font-size="12" fill="#334155">Abril</text>
  <path d="M 145 46 Q 170 28 190 32" stroke="#D97706" stroke-width="2" fill="none" stroke-dasharray="3,2"/>
  <text x="168" y="24" text-anchor="middle" font-size="11" font-weight="bold" fill="#B45309">+?</text>
</svg>"""


def svg_grafico_armadilha():
    # Eixo Y começa em 4! Altura visual engana se não ler os números.
    # y=4 at py=120, y=12 at py=20 => 1 unit = 12.5px
    def py(val):
        return 120 - (val - 4) * 12.5

    bars = [("Seg", 5, "#64748B"), ("Ter", 6, "#64748B"), ("Qua", 8, "#3B82F6"), ("Qui", 11, "#0F766E")]
    parts = [
        '<svg viewBox="0 0 360 155" class="q-svg" aria-label="Gráfico de barras com eixo Y começando em 4">',
        '<text x="195" y="14" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Vendas Diárias (em centenas de garrafas)</text>',
        '<line x1="55" y1="20" x2="55" y2="120" stroke="#334155" stroke-width="2"/>',
        '<line x1="55" y1="120" x2="335" y2="120" stroke="#334155" stroke-width="2"/>',
    ]
    for tick in [4, 6, 8, 10, 12]:
        y = py(tick)
        parts.append(f'<line x1="51" y1="{y}" x2="335" y2="{y}" stroke="#E2E8F0" stroke-width="1"/>')
        parts.append(f'<text x="46" y="{y+4}" text-anchor="end" font-size="10" fill="#475569">{tick}</text>')
    # Destaque visual sutil do eixo quebrado em 4
    parts.append('<rect x="26" y="113" width="24" height="14" rx="3" fill="#FEF3C7" stroke="#F59E0B"/>')
    parts.append('<text x="38" y="124" text-anchor="middle" font-size="10" font-weight="bold" fill="#B45309">4</text>')
    for idx, (label, val, col) in enumerate(bars):
        bx = 78 + idx * 65
        top = py(val)
        h = 120 - top
        parts.append(f'<rect x="{bx}" y="{top}" width="40" height="{h}" rx="3" fill="{col}"/>')
        parts.append(f'<text x="{bx+20}" y="{top-5}" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">{val}</text>')
        parts.append(f'<text x="{bx+20}" y="136" text-anchor="middle" font-size="11" fill="#334155">{label}</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_venn():
    return """<svg viewBox="0 0 360 155" class="q-svg" aria-label="Diagrama de Venn com 80 alunos">
  <rect x="12" y="10" width="336" height="135" rx="10" fill="#F8FAFC" stroke="#334155" stroke-width="2"/>
  <text x="24" y="28" font-size="11" font-weight="bold" fill="#0F172A">Total: 80 alunos</text>
  <circle cx="145" cy="78" r="48" fill="#3B82F6" fill-opacity="0.22" stroke="#1D4ED8" stroke-width="2"/>
  <circle cx="215" cy="78" r="48" fill="#10B981" fill-opacity="0.22" stroke="#047857" stroke-width="2"/>
  <text x="112" y="45" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E3A8A">Musculação</text>
  <text x="115" y="82" text-anchor="middle" font-size="12" fill="#1E3A8A">(48 ao todo)</text>
  <text x="248" y="45" text-anchor="middle" font-size="11" font-weight="bold" fill="#065F46">Natação</text>
  <text x="245" y="82" text-anchor="middle" font-size="12" fill="#065F46">(35 ao todo)</text>
  <circle cx="180" cy="78" r="16" fill="#FEF3C7" stroke="#D97706" stroke-width="1.8"/>
  <text x="180" y="83" text-anchor="middle" font-size="15" font-weight="bold" fill="#B45309">?</text>
  <text x="285" y="134" text-anchor="middle" font-size="11" font-weight="bold" fill="#DC2626">Nenhuma: 12</text>
</svg>"""


def svg_piscina_reta():
    return """<svg viewBox="0 0 350 150" class="q-svg" aria-label="Gráfico linear de esvaziamento da piscina">
  <line x1="52" y1="120" x2="320" y2="120" stroke="#334155" stroke-width="2"/>
  <line x1="52" y1="15" x2="52" y2="120" stroke="#334155" stroke-width="2"/>
  <text x="18" y="25" font-size="11" font-weight="bold" fill="#334155">V (L)</text>
  <text x="315" y="136" font-size="11" font-weight="bold" fill="#334155">t (h)</text>
  <!-- (0,1000) -> (52, 24), (4,200) -> (244, 100.8), (5,0) -> (292, 120) -->
  <line x1="52" y1="24" x2="292" y2="120" stroke="#2563EB" stroke-width="3"/>
  <line x1="244" y1="100.8" x2="244" y2="120" stroke="#94A3B8" stroke-dasharray="4,3"/>
  <line x1="52" y1="100.8" x2="244" y2="100.8" stroke="#94A3B8" stroke-dasharray="4,3"/>
  <circle cx="52" cy="24" r="4.5" fill="#1D4ED8"/>
  <text x="45" y="28" text-anchor="end" font-size="11" font-weight="bold" fill="#1E3A8A">1000</text>
  <circle cx="244" cy="100.8" r="4.5" fill="#1D4ED8"/>
  <text x="45" y="104" text-anchor="end" font-size="11" font-weight="bold" fill="#1E3A8A">200</text>
  <text x="244" y="135" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E3A8A">4</text>
  <circle cx="292" cy="120" r="5" fill="#DC2626"/>
  <text x="292" y="136" text-anchor="middle" font-size="12" font-weight="bold" fill="#DC2626">?</text>
</svg>"""


def svg_parabola_minimo():
    # C(x) = x^2 - 10x + 40; vertex (5, 15); (0, 40); (10, 40)
    # x_px = 55 + x * 22; y_px = 128 - C * 2.3
    pts = []
    for k in range(21):
        x = k * 0.5
        c = x * x - 10 * x + 40
        px = 55 + x * 22
        py = 128 - c * 2.3
        pts.append(f"{px:.1f},{py:.1f}")
    vx = 55 + 5 * 22
    vy = 128 - 15 * 2.3
    y0 = 128 - 40 * 2.3
    return f"""<svg viewBox="0 0 340 155" class="q-svg" aria-label="Parábola com mínimo em x=5">
  <line x1="45" y1="128" x2="310" y2="128" stroke="#334155" stroke-width="2"/>
  <line x1="55" y1="15" x2="55" y2="132" stroke="#334155" stroke-width="2"/>
  <polyline points="{' '.join(pts)}" fill="none" stroke="#6D28D9" stroke-width="3"/>
  <circle cx="55" cy="{y0:.1f}" r="4.5" fill="#6D28D9"/>
  <text x="47" y="{y0+4:.1f}" text-anchor="end" font-size="11" font-weight="bold" fill="#4C1D95">40</text>
  <line x1="{vx:.1f}" y1="{vy:.1f}" x2="{vx:.1f}" y2="128" stroke="#94A3B8" stroke-dasharray="4,3"/>
  <line x1="55" y1="{vy:.1f}" x2="{vx:.1f}" y2="{vy:.1f}" stroke="#94A3B8" stroke-dasharray="4,3"/>
  <circle cx="{vx:.1f}" cy="{vy:.1f}" r="5.5" fill="#DC2626"/>
  <text x="{vx:.1f}" y="143" text-anchor="middle" font-size="11" font-weight="bold" fill="#4C1D95">5</text>
  <text x="47" y="{vy+4:.1f}" text-anchor="end" font-size="12" font-weight="bold" fill="#DC2626">?</text>
  <text x="296" y="143" font-size="11" fill="#334155">x</text>
  <text x="35" y="20" font-size="11" fill="#334155">C(x)</text>
</svg>"""


def svg_canteiro_muro():
    return """<svg viewBox="0 0 340 140" class="q-svg" aria-label="Canteiro retangular encostado em um muro">
  <rect x="40" y="18" width="260" height="16" fill="#94A3B8" stroke="#334155" stroke-width="1.5"/>
  <text x="170" y="30" text-anchor="middle" font-size="11" font-weight="bold" fill="#FFFFFF">MURO DE ALVENARIA (sem tela aqui!)</text>
  <rect x="75" y="34" width="190" height="80" fill="#DCFCE7" stroke="#15803D" stroke-width="3"/>
  <text x="62" y="78" text-anchor="end" font-size="13" font-weight="bold" fill="#166534">x</text>
  <text x="278" y="78" text-anchor="start" font-size="13" font-weight="bold" fill="#166534">x</text>
  <text x="170" y="130" text-anchor="middle" font-size="12" font-weight="bold" fill="#166534">y = 60 − 2x</text>
  <text x="170" y="79" text-anchor="middle" font-size="13" font-weight="bold" fill="#166534">Área Máxima = ?</text>
</svg>"""


def svg_pitagoras_5_12():
    return """<svg viewBox="0 0 340 140" class="q-svg" aria-label="Triângulo retângulo com catetos 5m e 12m">
  <polygon points="65,112 265,112 265,30" fill="#FEF3C7" stroke="#B45309" stroke-width="2.5"/>
  <rect x="251" y="98" width="14" height="14" fill="none" stroke="#B45309" stroke-width="2"/>
  <text x="165" y="130" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">12 m</text>
  <text x="274" y="76" font-size="13" font-weight="bold" fill="#0F172A">5 m</text>
  <text x="150" y="62" text-anchor="middle" font-size="14" font-weight="bold" fill="#DC2626">d = ?</text>
</svg>"""


def svg_semelhanca_sombra():
    return """<svg viewBox="0 0 360 140" class="q-svg" aria-label="Poste e placa projetando sombras proporcionais">
  <line x1="20" y1="115" x2="340" y2="115" stroke="#334155" stroke-width="2"/>
  <!-- Placa -->
  <line x1="70" y1="68" x2="70" y2="115" stroke="#1D4ED8" stroke-width="4"/>
  <line x1="70" y1="68" x2="115" y2="115" stroke="#F59E0B" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="58" y="94" text-anchor="end" font-size="11" font-weight="bold" fill="#1D4ED8">1,8 m</text>
  <text x="93" y="130" text-anchor="middle" font-size="11" font-weight="bold" fill="#334155">1,2 m</text>
  <!-- Poste -->
  <line x1="200" y1="22" x2="200" y2="115" stroke="#0F766E" stroke-width="5"/>
  <line x1="200" y1="22" x2="315" y2="115" stroke="#F59E0B" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="190" y="70" text-anchor="end" font-size="13" font-weight="bold" fill="#DC2626">H = ?</text>
  <text x="258" y="130" text-anchor="middle" font-size="11" font-weight="bold" fill="#334155">4,0 m (sombra)</text>
</svg>"""


def svg_calcada():
    return """<svg viewBox="0 0 340 150" class="q-svg" aria-label="Piscina 8m por 5m cercada por calçada de 1m de largura">
  <rect x="65" y="16" width="210" height="118" rx="4" fill="#FDE68A" stroke="#B45309" stroke-width="2"/>
  <rect x="92" y="38" width="156" height="74" rx="3" fill="#60A5FA" stroke="#1E40AF" stroke-width="2"/>
  <text x="170" y="80" text-anchor="middle" font-size="13" font-weight="bold" fill="#FFFFFF">Piscina: 8 m × 5 m</text>
  <text x="170" y="31" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">1 m</text>
  <text x="170" y="127" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">1 m</text>
  <text x="79" y="79" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">1 m</text>
  <text x="261" y="79" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">1 m</text>
</svg>"""


def svg_hexagono():
    import math
    cx, cy, r = 170, 74, 52
    pts = []
    lines = []
    for k in range(6):
        ang = math.radians(60 * k)
        x = cx + r * math.cos(ang)
        y = cy + r * math.sin(ang)
        pts.append(f"{x:.1f},{y:.1f}")
        lines.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#B45309" stroke-width="1.5" stroke-dasharray="4,3"/>')
    return f"""<svg viewBox="0 0 340 148" class="q-svg" aria-label="Hexágono regular dividido em 6 triângulos equiláteros">
  <polygon points="{' '.join(pts)}" fill="#FEF3C7" stroke="#B45309" stroke-width="2.5"/>
  {''.join(lines)}
  <text x="170" y="140" text-anchor="middle" font-size="12" font-weight="bold" fill="#92400E">Lado L = 4 m (6 triângulos equiláteros)</text>
</svg>"""


def svg_rotulo_cilindro():
    return """<svg viewBox="0 0 360 125" class="q-svg" aria-label="Cilindro com rótulo desenrolado em retângulo 30cm por 10cm">
  <ellipse cx="62" cy="30" rx="28" ry="10" fill="#FED7AA" stroke="#C2410C" stroke-width="2"/>
  <path d="M 34 30 L 34 90 A 28 10 0 0 0 90 90 L 90 30" fill="#FFEDD5" stroke="#C2410C" stroke-width="2"/>
  <ellipse cx="62" cy="90" rx="28" ry="10" fill="none" stroke="#C2410C" stroke-width="1.5" stroke-dasharray="3,2"/>
  <line x1="62" y1="30" x2="90" y2="30" stroke="#DC2626" stroke-width="2"/>
  <text x="76" y="25" text-anchor="middle" font-size="11" font-weight="bold" fill="#DC2626">R = ?</text>
  <path d="M 110 60 L 150 60" stroke="#334155" stroke-width="2.5" fill="none"/>
  <polygon points="150,55 160,60 150,65" fill="#334155"/>
  <rect x="175" y="34" width="150" height="52" fill="#FFEDD5" stroke="#C2410C" stroke-width="2"/>
  <text x="250" y="64" text-anchor="middle" font-size="12" font-weight="bold" fill="#9A3412">Rótulo Esticado</text>
  <text x="250" y="102" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">30 cm</text>
  <text x="333" y="64" font-size="12" font-weight="bold" fill="#0F172A">10 cm</text>
</svg>"""


def svg_cubos_vistas():
    """Gera peça 3D em projeção oblíqua (alturas [3, 2, 1] da esq para dir) com seta de Frente."""
    # Grid: gx in [0, 1, 2], gy_back in [0 (frente), 1 (trás)]
    # Heights:
    heights = {
        (0, 0): 1, (0, 1): 3,
        (1, 0): 2, (1, 1): 0,
        (2, 0): 1, (2, 1): 1,
    }
    u = 24
    ox, oy = 115, 118
    dx_b, dy_b = 11, -8  # profundidade indo para trás-direita-cima

    def project(x, y_back, z):
        px = ox + x * u + y_back * dx_b
        py = oy - z * u + y_back * dy_b
        return px, py

    voxels = []
    for (gx, gy), h in heights.items():
        for gz in range(h):
            voxels.append((gx, gy, gz))
    # Painter's order: maior gy_back primeiro, depois menor gz, depois menor gx
    voxels.sort(key=lambda v: (-v[1], v[2], v[0]))

    svg = [
        '<svg viewBox="0 0 360 165" class="q-svg" aria-label="Pilha de cubos com seta indicando a Vista Frontal">',
        '<text x="175" y="15" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Peça montada com cubos unitários</text>',
    ]
    for gx, gy, gz in voxels:
        p000 = project(gx, gy, gz)
        p100 = project(gx + 1, gy, gz)
        p101 = project(gx + 1, gy, gz + 1)
        p001 = project(gx, gy, gz + 1)
        p011 = project(gx, gy + 1, gz + 1)
        p111 = project(gx + 1, gy + 1, gz + 1)
        p110 = project(gx + 1, gy + 1, gz)

        # Face frontal
        svg.append(f'<polygon points="{p000[0]},{p000[1]} {p100[0]},{p100[1]} {p101[0]},{p101[1]} {p001[0]},{p001[1]}" fill="#FDBA74" stroke="#9A3412" stroke-width="1.3"/>')
        # Face topo
        svg.append(f'<polygon points="{p001[0]},{p001[1]} {p101[0]},{p101[1]} {p111[0]},{p111[1]} {p011[0]},{p011[1]}" fill="#FED7AA" stroke="#9A3412" stroke-width="1.3"/>')
        # Face lateral direita
        svg.append(f'<polygon points="{p100[0]},{p100[1]} {p110[0]},{p110[1]} {p111[0]},{p111[1]} {p101[0]},{p101[1]}" fill="#FB923C" stroke="#9A3412" stroke-width="1.3"/>')

    # Seta grande de Vista Frontal olhando de baixo para cima
    svg.append('<line x1="151" y1="152" x2="151" y2="128" stroke="#DC2626" stroke-width="3"/>')
    svg.append('<polygon points="145,131 151,120 157,131" fill="#DC2626"/>')
    svg.append('<text x="165" y="148" font-size="11" font-weight="bold" fill="#DC2626">FRENTE (observador)</text>')
    svg.append("</svg>")
    return "".join(svg)


def svg_rampa_30():
    return """<svg viewBox="0 0 340 135" class="q-svg" aria-label="Rampa de 8 metros com ângulo de 30 graus">
  <polygon points="50,108 265,108 265,42" fill="#FFE4E6" stroke="#BE123C" stroke-width="2.5"/>
  <rect x="252" y="95" width="13" height="13" fill="none" stroke="#BE123C" stroke-width="1.8"/>
  <text x="148" y="65" text-anchor="middle" font-size="13" font-weight="bold" fill="#9F1239">8 m</text>
  <text x="275" y="79" font-size="13" font-weight="bold" fill="#DC2626">h = ?</text>
  <path d="M 92 108 A 42 42 0 0 0 88 96" fill="none" stroke="#BE123C" stroke-width="2"/>
  <text x="108" y="102" font-size="12" font-weight="bold" fill="#9F1239">30°</text>
</svg>"""


def svg_analitica_ab():
    # A(2,1), B(8,9). Map x in [0..10], y in [0..10]
    # px = 45 + x*24; py = 128 - y*11
    def pt(x, y):
        return 45 + x * 24, 128 - y * 11

    ax, ay = pt(2, 1)
    bx, by = pt(8, 9)
    cx, cy = pt(8, 1)
    return f"""<svg viewBox="0 0 330 145" class="q-svg" aria-label="Plano cartesiano com pontos A(2,1) e B(8,9)">
  <line x1="35" y1="128" x2="295" y2="128" stroke="#334155" stroke-width="1.8"/>
  <line x1="45" y1="12" x2="45" y2="135" stroke="#334155" stroke-width="1.8"/>
  <line x1="{ax}" y1="{ay}" x2="{cx}" y2="{cy}" stroke="#059669" stroke-width="2" stroke-dasharray="5,3"/>
  <line x1="{cx}" y1="{cy}" x2="{bx}" y2="{by}" stroke="#059669" stroke-width="2" stroke-dasharray="5,3"/>
  <line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#DC2626" stroke-width="3"/>
  <circle cx="{ax}" cy="{ay}" r="5" fill="#1D4ED8"/>
  <text x="{ax-6}" y="{ay+15}" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E3A8A">A(2, 1)</text>
  <circle cx="{bx}" cy="{by}" r="5" fill="#1D4ED8"/>
  <text x="{bx+10}" y="{by-6}" font-size="11" font-weight="bold" fill="#1E3A8A">B(8, 9)</text>
  <text x="{(ax+cx)/2}" y="{cy+14}" text-anchor="middle" font-size="11" font-weight="bold" fill="#059669">Δx = 6</text>
  <text x="{cx+8}" y="{(cy+by)/2+4}" font-size="11" font-weight="bold" fill="#059669">Δy = 8</text>
  <text x="{(ax+bx)/2-14}" y="{(ay+by)/2-4}" text-anchor="middle" font-size="12" font-weight="bold" fill="#DC2626">d = ?</text>
</svg>"""


# ==============================================================================
# BANCO DE 60 QUESTÕES RÁPIDAS ESTILO ENEM (5 POR MÓDULO M01–M12)
# ==============================================================================

QUESTIONS = [
    # -------------------------- M01: BASE ZERO & CONTAS -----------------------
    {
        "id": "Q01", "mod": "M01", "topic": "Regras de Sinais & Prioridade", "target_sec": 35,
        "stem": (
            "Um aplicativo de entregas calcula o bônus diário (em reais) de um entregador pela expressão "
            "<b>B = 40 − 3 × (−4) + 18 ÷ 3</b>. Qual é o valor final do bônus <b>B</b>?"
        ),
        "svg": None,
        "cola": "Prioridade (PEMDAS): resolva <b>×</b> e <b>÷</b> ANTES de somar ou subtrair! E na multiplicação: <b>(−) × (−) = (+)</b>.",
        "hint": "Calcule primeiro os blocos <b>−3 × (−4)</b> e <b>18 ÷ 3</b> separadamente, respeitando o sinal positivo do produto de dois negativos.",
        "options": ["R$ 18,00", "R$ 22,00", "R$ 34,00", "R$ 46,00", "R$ 58,00"],
        "answer": 4,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> Multiplicação e divisão vêm primeiro: <code>−3 × (−4) = +12</code> e <code>18 ÷ 3 = 6</code>.<br>"
            "<b>Passo 2:</b> Agora some tudo: <code>B = 40 + 12 + 6 = 58</code>.<br>"
            "<b>Pegadinha:</b> Quem esquece que (−) × (−) dá (+) faz <code>40 − 12 + 6 = 34</code>."
        ),
    },
    {
        "id": "Q02", "mod": "M01", "topic": "Subtração de Frações", "target_sec": 45,
        "stem": (
            "Um reservatório começou o dia com " + frac(3, 4) + " de sua capacidade ocupada. "
            "Durante a manhã, foi consumido " + frac(1, 3) + " da <b>capacidade total</b> desse reservatório. "
            "Que fração da capacidade total restou no reservatório?"
        ),
        "svg": svg_tanque(),
        "cola": "Soma/Subtração de frações (Regra da Borboleta): <b>" + frac("a", "b") + " − " + frac("c", "d") + " = " + frac("a·d − b·c", "b·d") + "</b>. Nunca subtraia os denominadores direto!",
        "hint": "Multiplique cruzado para igualar no denominador comum <code>4 × 3 = 12</code> e depois subtraia os numeradores.",
        "options": [frac(1, 6), frac(2, 7), frac(1, 3), frac(5, 12), frac(1, 2)],
        "answer": 3,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> Pela borboleta (ou MMC = 12): <code>" + frac(3, 4) + " = " + frac(9, 12) + "</code> e <code>" + frac(1, 3) + " = " + frac(4, 12) + "</code>.<br>"
            "<b>Passo 2:</b> Subtraindo: <code>" + frac("9 − 4", 12) + " = " + frac(5, 12) + "</code>.<br>"
            "<b>Pegadinhas:</b> <code>2/7</code> vem do erro proibido de subtrair em cima (3−1) e somar embaixo (4+3); <code>1/2</code> seria se consumisse 1/3 <i>do que havia</i>."
        ),
    },
    {
        "id": "Q03", "mod": "M01", "topic": "Divisão de Frações", "target_sec": 40,
        "stem": (
            "Uma pequena fábrica produziu <b>12 litros</b> de suco concentrado e vai envazar tudo em garrafas de "
            + frac(3, 4) + " de litro. Quantas garrafas cheias serão obtidas?"
        ),
        "svg": None,
        "cola": "Divisão de frações: <b>conserva a 1ª e multiplica pelo inverso da 2ª</b>! Dividir por " + frac(3, 4) + " é o mesmo que multiplicar por " + frac(4, 3) + ".",
        "hint": "Como cada garrafa tem <b>menos de 1 litro</b> (0,75 L), cabem <b>mais de 12 garrafas</b>!",
        "options": ["3 garrafas", "4 garrafas", "9 garrafas", "12 garrafas", "16 garrafas"],
        "answer": 4,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> Queremos saber quantas vezes " + frac(3, 4) + " cabe em 12, ou seja, <code>12 ÷ " + frac(3, 4) + "</code>.<br>"
            "<b>Passo 2:</b> Conserva a 1ª e inverte a 2ª: <code>12 × " + frac(4, 3) + " = " + frac(48, 3) + " = 16</code> garrafas.<br>"
            "<b>Pegadinha:</b> Quem multiplica direto <code>12 × 3/4</code> acha <code>9</code> (menor que 12!)."
        ),
    },
    {
        "id": "Q04", "mod": "M01", "topic": "Notação Científica & Potências", "target_sec": 50,
        "stem": (
            "Um satélite transmitiu um arquivo de <b>15.000.000 bytes</b> a uma taxa de <b>6 × 10³ bytes por segundo</b>. "
            "Em notação científica, quantos segundos durou essa transmissão?"
        ),
        "svg": None,
        "cola": "Notação científica exige <b>a × 10ⁿ com 1 ≤ a &lt; 10</b>. Na divisão de potências de 10: <code>10⁷ ÷ 10³ = 10⁷⁻³ = 10⁴</code>.",
        "hint": "Escreva <code>15.000.000 = 15 × 10⁶</code> antes de dividir por <code>6 × 10³</code>. Depois ajuste a vírgula para ficar entre 1 e 10.",
        "options": ["2,5 × 10³", "25 × 10³", "2,5 × 10⁵", "2,5 × 10⁹", "2,5 × 10¹⁰"],
        "answer": 0,
        "elim": [2, 4],
        "why": (
            "<b>Passo 1:</b> <code>15.000.000 = 15 × 10⁶</code> (6 zeros).<br>"
            "<b>Passo 2:</b> Dividindo: <code>(15 ÷ 6) × 10⁶⁻³ = 2,5 × 10³</code> segundos (= 2.500 s).<br>"
            "<b>Pegadinha:</b> Se escrever <code>1,5 × 10⁷ ÷ 6 × 10³ = 0,25 × 10⁴</code>, ao andar a vírgula para direita (0,25 → 2,5), o expoente <b>diminui 1</b> (10⁴ → 10³), não aumenta!"
        ),
    },
    {
        "id": "Q05", "mod": "M01", "topic": "Equação do 1º Grau", "target_sec": 45,
        "stem": (
            "Um técnico de informática cobra <b>R$ 60,00</b> de taxa fixa de visita mais <b>R$ 40,00 por hora</b> trabalhada. "
            "Se a conta final de um cliente foi <b>R$ 260,00</b>, quantas horas durou o atendimento?"
        ),
        "svg": None,
        "cola": "Equação do 1º grau: <code>Valor Total = Fixo + Preço/hora × x</code>. Passe o termo fixo subtraindo antes de dividir!",
        "hint": "Desconte primeiro a taxa fixa de R$ 60 dos R$ 260 pagos, e só depois divida o restante pelo valor da hora.",
        "options": ["3 horas", "4 horas", "5 horas", "6,5 horas", "8 horas"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Monte: <code>60 + 40x = 260</code>.<br>"
            "<b>Passo 2:</b> Passe o 60 subtraindo: <code>40x = 260 − 60 = 200</code>.<br>"
            "<b>Passo 3:</b> <code>x = 200 ÷ 40 = 5 horas</code>.<br>"
            "<b>Pegadinha:</b> Dividir direto <code>260 ÷ 40 = 6,5</code> esquece de tirar a visita; somar +60 dá <code>8</code>."
        ),
    },

    # -------------------------- M02: PROPORÇÃO, REGRA DE 3 & ESCALA -----------
    {
        "id": "Q06", "mod": "M02", "topic": "Divisão Proporcional", "target_sec": 45,
        "stem": (
            "Ana e Bruno abriram uma lanchonete investindo <b>R$ 6.000</b> e <b>R$ 9.000</b>, respectivamente. "
            "Dividiram um lucro de <b>R$ 5.000</b> de forma diretamente proporcional ao investimento. Quanto Bruno recebeu?"
        ),
        "svg": None,
        "cola": "Divisão proporcional: chame as partes de <code>6k</code> e <code>9k</code> (ou simplifique para <code>2k</code> e <code>3k</code>), ache o valor de <b>1 cota k</b> e multiplique pela parte pedida!",
        "hint": "Simplificando 6.000 e 9.000 por 3.000, a divisão fica em <b>2 partes</b> para Ana e <b>3 partes</b> para Bruno (5 partes no total).",
        "options": ["R$ 1.500", "R$ 2.000", "R$ 2.500", "R$ 3.000", "R$ 3.500"],
        "answer": 3,
        "elim": [0, 2],
        "why": (
            "<b>Passo 1:</b> Simplificando a razão 6.000 : 9.000, temos <code>2 : 3</code> (total de <code>2 + 3 = 5</code> cotas).<br>"
            "<b>Passo 2:</b> Valor de cada cota: <code>5.000 ÷ 5 = R$ 1.000</code>.<br>"
            "<b>Passo 3:</b> Bruno tem 3 cotas: <code>3 × 1.000 = R$ 3.000</code> (Ana fica com R$ 2.000)."
        ),
    },
    {
        "id": "Q07", "mod": "M02", "topic": "Regra de 3 Inversa", "target_sec": 35,
        "stem": (
            "Dirigindo a <b>80 km/h</b>, um caminhoneiro completa uma entrega em <b>3 horas</b>. "
            "Se aumentar sua velocidade média para <b>120 km/h</b>, em quanto tempo fará o mesmo trajeto?"
        ),
        "svg": None,
        "cola": "Grandezas <b>INVERSAS</b> (mais velocidade = menos tempo): <b>multiplica RETO em linha</b> (<code>V₁·T₁ = V₂·T₂</code>), nunca em X!",
        "hint": "Se o caminhão vai mais rápido, ele deve gastar <b>MENOS de 3 horas</b>! Elimine o que for maior.",
        "options": ["1,5 h", "2,0 h", "2,5 h", "4,0 h", "4,5 h"],
        "answer": 1,
        "elim": [3, 4],
        "why": (
            "<b>Passo 1:</b> Velocidade e tempo são inversamente proporcionais (dobrou a pressa, caiu o tempo).<br>"
            "<b>Passo 2:</b> Multiplique reto: <code>80 × 3 = 120 × t</code> → <code>240 = 120t</code> → <code>t = 2,0 horas</code>.<br>"
            "<b>Pegadinha:</b> Quem multiplica cruzado encontra o absurdo de <code>4,5 h</code> (andou mais rápido e demorou mais!)."
        ),
    },
    {
        "id": "Q08", "mod": "M02", "topic": "Regra de 3 Composta", "target_sec": 55,
        "stem": (
            "Numa gráfica, <b>4 impressoras</b> idênticas imprimem <b>1.200 apostilas</b> em <b>3 horas</b>. "
            "Quantas horas <b>6 impressoras</b> iguais levarão para imprimir <b>3.600 apostilas</b>?"
        ),
        "svg": None,
        "cola": "Regra de 3 Composta: isole a coluna do <code>x</code> (Tempo) e compare cada grandeza com ela: se for <b>direta</b> mantenha a fração; se for <b>inversa</b> inverta!",
        "hint": "Mais apostilas exigem <b>mais tempo</b> (direta); mais impressoras juntas gastam <b>menos tempo</b> (inversa).",
        "options": ["2,0 h", "4,5 h", "6,0 h", "9,0 h", "13,5 h"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Monte <code>x = 3 × (fator impressoras) × (fator apostilas)</code>.<br>"
            "<b>Passo 2:</b> Mais impressoras (4→6) dão MENOS tempo (inverte: <code>" + frac(4, 6) + "</code>); mais apostilas (1.200→3.600) dão MAIS tempo (mantém: <code>" + frac(3600, 1200) + " = 3</code>).<br>"
            "<b>Passo 3:</b> <code>x = 3 × " + frac(4, 6) + " × 3 = 6 horas</code>. (Dica mental: 3.600 é o triplo de 1.200 → levaria 9 h com 4 máquinas; com 6 máquinas cai por 4/6 → 6 h!)"
        ),
    },
    {
        "id": "Q09", "mod": "M02", "topic": "Escala Linear (cm para km)", "target_sec": 40,
        "stem": (
            "Em um mapa turístico de escala <b>1 : 250.000</b>, a distância em linha reta entre duas cachoeiras mede <b>8 cm</b>. "
            "Qual é a distância real entre elas, em <b>quilômetros</b>?"
        ),
        "svg": svg_escala_mapa(),
        "cola": "Escala <code>1 : N</code> → multiplique a medida do mapa por <code>N</code> e depois <b>corte 5 zeros</b> (÷ 100.000) para virar km!",
        "hint": "Como <code>1 km = 100.000 cm</code>, corte os 5 zeros de 250.000 logo no início: <code>1 cm no mapa = 2,5 km</code> no real!",
        "options": ["2 km", "20 km", "200 km", "2.000 km", "31,25 km"],
        "answer": 1,
        "elim": [0, 3],
        "why": (
            "<b>Passo 1:</b> Real em cm = <code>8 × 250.000 = 2.000.000 cm</code>.<br>"
            "<b>Passo 2:</b> Converter cm → km: corte 5 zeros (÷ 100.000): <code>20 km</code>!<br>"
            "<b>Pegadinha:</b> Cortar só 3 zeros dá <code>2.000</code> (isso seria se fosse metros, não cm!)."
        ),
    },
    {
        "id": "Q10", "mod": "M02", "topic": "Escala de Área (k²)", "target_sec": 60,
        "stem": (
            "A maquete de um parque urbano foi feita na escala <b>1 : 200</b>. Se o lago na maquete ocupa "
            "uma área de <b>15 cm²</b>, qual é a área real do lago, em <b>metros quadrados (m²)</b>?"
        ),
        "svg": None,
        "cola": "Escala de <b>ÁREA usa k²</b>! Primeiro ache quanto 1 cm vale em metros: <code>200 cm = 2 m</code>. Então <code>1 cm²</code> na maquete = <code>2² = 4 m²</code> no real!",
        "hint": "Transforme <code>1 : 200</code> em escala de metros: cada <code>1 cm</code> mede <code>2 m</code>. Como é ÁREA (2 dimensões), eleve o fator 2 ao quadrado!",
        "options": ["6 m²", "30 m²", "60 m²", "300 m²", "600 m²"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Atalho de Ouro:</b> <code>1 cm → 200 cm = 2 m</code>.<br>"
            "Como área tem largura × comprimento, multiplicamos por <b>2² = 4</b>: cada <code>1 cm²</code> representa <code>4 m²</code>.<br>"
            "Logo, <code>15 × 4 = 60 m²</code>.<br>"
            "<b>Pegadinha nº 1 do ENEM:</b> Multiplicar por 2 (escala linear) dá <code>30 m²</code>!"
        ),
    },

    # -------------------------- M03: PORCENTAGEM & JUROS ----------------------
    {
        "id": "Q11", "mod": "M03", "topic": "Porcentagem Mental", "target_sec": 30,
        "stem": (
            "Uma bicicleta custa <b>R$ 800,00</b>, mas a loja oferece <b>15% de desconto</b> para pagamento via Pix. "
            "Qual valor o cliente pagará pela bicicleta no Pix?"
        ),
        "svg": None,
        "cola": "Cálculo mental de %: <b>10%</b> = corte 1 zero (ou ande a vírgula 1 casa); <b>5%</b> = metade de 10%; desconto = <code>Total − Desconto</code> (ou <code>× 0,85</code>).",
        "hint": "Ache 10% de 800 e some com a metade disso (5%). Cuidado: o enunciado quer o <b>valor final pago</b>, não só o desconto!",
        "options": ["R$ 120,00", "R$ 640,00", "R$ 680,00", "R$ 720,00", "R$ 920,00"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> <code>10% de 800 = 80</code>; <code>5% = 40</code>. Logo, o desconto de 15% é <code>80 + 40 = R$ 120</code>.<br>"
            "<b>Passo 2:</b> Preço final = <code>800 − 120 = R$ 680,00</code>.<br>"
            "<b>Pegadinhas:</b> R$ 120 é só o desconto; R$ 920 é aumento em vez de desconto."
        ),
    },
    {
        "id": "Q12", "mod": "M03", "topic": "Aumentos e Descontos Sucessivos", "target_sec": 45,
        "stem": (
            "Em janeiro, um produto teve aumento de <b>20%</b>. Em fevereiro, ganhou <b>20% de desconto</b> sobre o preço de janeiro. "
            "Comparado ao preço original de antes de janeiro, o preço final ficou:"
        ),
        "svg": None,
        "cola": "Nunca some porcentagens sucessivas! Multiplique os fatores: subir 20% = <b>× 1,20</b>; cair 20% = <b>× 0,80</b>.",
        "hint": "Teste com um preço fictício de <b>R$ 100</b>: suba 20% (vai a 120) e depois tire 20% <b>de 120</b>!",
        "options": [
            "4% mais barato",
            "2% mais barato",
            "Igual ao preço original",
            "4% mais caro",
            "8% mais barato",
        ],
        "answer": 0,
        "elim": [3, 4],
        "why": (
            "<b>Método dos Fatores:</b> <code>1,20 × 0,80 = 0,96</code> (equivalente a 96% do inicial, ou seja, <b>4% mais barato</b>!).<br>"
            "<b>Simulando com R$ 100:</b> sobe 20% → <code>R$ 120</code>. Tira 20% de 120 (R$ 24) → <code>R$ 96</code>.<br>"
            "<b>Pegadinha:</b> Achar que +20% e −20% voltam ao zero!"
        ),
    },
    {
        "id": "Q13", "mod": "M03", "topic": "Variação Percentual", "target_sec": 45,
        "stem": (
            "A conta de energia elétrica de uma família passou de <b>R$ 200,00</b> em março para <b>R$ 250,00</b> em abril. "
            "Qual foi o aumento percentual dessa conta de março para abril?"
        ),
        "svg": svg_energia_barras(),
        "cola": "Variação % = <b>" + frac("Diferença", "Valor Inicial") + "</b>! Sempre divida pelo valor de <b>ANTES</b> (referência).",
        "hint": "O aumento foi de R$ 50 em cima do valor inicial de março (R$ 200). Quanto R$ 50 representa de R$ 200?",
        "options": ["20%", "25%", "40%", "50%", "125%"],
        "answer": 1,
        "elim": [3, 4],
        "why": (
            "<b>Passo 1:</b> Diferença = <code>250 − 200 = 50</code>.<br>"
            "<b>Passo 2:</b> Divida pelo INICIAL (200): <code>" + frac(50, 200) + " = " + frac(1, 4) + " = 0,25 = 25%</code>.<br>"
            "<b>Pegadinha clássica:</b> Dividir 50 por 250 (valor final!) daria <code>20%</code>; achar que subir R$ 50 é <code>50%</code> só vale quando o início é R$ 100."
        ),
    },
    {
        "id": "Q14", "mod": "M03", "topic": "Descobrir Valor Antes do Aumento", "target_sec": 55,
        "stem": (
            "Após um reajuste de <b>25%</b>, o aluguel de uma sala passou a ser <b>R$ 1.500,00</b>. "
            "Qual era o valor do aluguel <b>antes</b> desse reajuste?"
        ),
        "svg": None,
        "cola": "Para voltar ao passado: se hoje = <code>Antigo × 1,25</code>, então <b>Antigo = Hoje ÷ 1,25</b> (nunca subtraia 25% de hoje!).",
        "hint": "O valor R$ 1.500 já representa <b>125%</b> do valor original. Não tire 25% de 1.500 — divida por 1,25!",
        "options": ["R$ 1.125,00", "R$ 1.200,00", "R$ 1.250,00", "R$ 1.375,00", "R$ 1.875,00"],
        "answer": 1,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Subir 25% é multiplicar por <code>1,25</code> (que é 5/4): <code>Antigo × 1,25 = 1.500</code>.<br>"
            "<b>Passo 2:</b> <code>Antigo = 1.500 ÷ 1,25 = R$ 1.200,00</code>. (Conferindo: 25% de 1.200 é 300; 1.200 + 300 = 1.500!)<br>"
            "<b>Pegadinha nº 1:</b> Tirar 25% de 1.500 dá <code>R$ 1.125</code>, que é errado pois a base do aumento era menor!"
        ),
    },
    {
        "id": "Q15", "mod": "M03", "topic": "Juros Simples vs. Compostos", "target_sec": 50,
        "stem": (
            "Um capital de <b>R$ 1.000,00</b> foi aplicado a juros <b>compostos</b> de <b>10% ao mês</b> durante <b>2 meses</b>. "
            "Quanto esse investimento rendeu <b>a mais</b> do que renderia se fosse a juros simples?"
        ),
        "svg": None,
        "cola": "Simples: <code>J = C·i·t</code> (mesmo valor todo mês). Compostos: <code>M = C(1+i)ᵗ</code> (juros sobre juros!).",
        "hint": "No 1º mês ambos rendem igual (R$ 100). A diferença surge só no 2º mês, quando os juros compostos incidem também sobre esses R$ 100!",
        "options": ["R$ 0,00", "R$ 10,00", "R$ 20,00", "R$ 100,00", "R$ 210,00"],
        "answer": 1,
        "elim": [0, 3],
        "why": (
            "<b>Simples:</b> 10% de 1.000 = R$ 100/mês → em 2 meses = <code>R$ 200</code> de juros (total R$ 1.200).<br>"
            "<b>Compostos:</b> <code>1.000 × 1,10² = 1.000 × 1,21 = R$ 1.210</code> → juros = <code>R$ 210</code>.<br>"
            "<b>Diferença:</b> <code>210 − 200 = R$ 10,00</code> (exatamente 10% sobre os R$ 100 de juros do 1º mês!)."
        ),
    },

    # -------------------------- M04: GRÁFICOS & ESTATÍSTICA -------------------
    {
        "id": "Q16", "mod": "M04", "topic": "Armadilha de Eixo & Escala", "target_sec": 45,
        "stem": (
            "O gráfico mostra a venda de garrafas de água de segunda a quinta-feira. "
            "Qual é a <b>diferença real de garrafas</b> vendidas entre quinta-feira e segunda-feira?"
        ),
        "svg": svg_grafico_armadilha(),
        "cola": "Regra dos gráficos do ENEM: sempre leia o <b>título/unidade do eixo</b> (ex.: 'em centenas') e desconfie de eixos que não começam no zero!",
        "hint": "A barra de quinta mostra <b>11</b> e a de segunda mostra <b>5</b>, mas leia a unidade no título do gráfico!",
        "options": ["6 garrafas", "500 garrafas", "600 garrafas", "700 garrafas", "1.600 garrafas"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Quinta = <code>11 centenas = 1.100</code>; Segunda = <code>5 centenas = 500</code>.<br>"
            "<b>Passo 2:</b> Diferença = <code>1.100 − 500 = 600 garrafas</code>.<br>"
            "<b>Pegadinha:</b> O eixo começa no 4 para dar ilusão de barra gigante, e responder <code>6</code> esquece que está em centenas!"
        ),
    },
    {
        "id": "Q17", "mod": "M04", "topic": "Média Ponderada", "target_sec": 55,
        "stem": (
            "Numa pequena empresa, <b>3 estagiários</b> ganham R$ 1.200 cada, <b>5 técnicos</b> ganham R$ 2.000 cada "
            "e <b>2 gerentes</b> ganham R$ 5.200 cada. Qual é o salário médio de todos os funcionários?"
        ),
        "svg": None,
        "cola": "Média Ponderada: <b>soma de (valor × quantidade) ÷ total de pessoas</b> (NUNCA divida pela quantidade de linhas!).",
        "hint": "Calcule a folha salarial total somando os 3 grupos e divida por <code>3 + 5 + 2 = 10</code> funcionários.",
        "options": ["R$ 2.000", "R$ 2.200", "R$ 2.400", "R$ 2.800", "R$ 3.400"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Folha total = <code>3×1.200 + 5×2.000 + 2×5.200 = 3.600 + 10.000 + 10.400 = R$ 24.000</code>.<br>"
            "<b>Passo 2:</b> Total de funcionários = <code>3 + 5 + 2 = 10</code>.<br>"
            "<b>Passo 3:</b> Média = <code>24.000 ÷ 10 = R$ 2.400</code>.<br>"
            "<b>Pegadinha:</b> Fazer média simples das 3 faixas <code>(1.200+2.000+5.200)÷3</code> daria R$ 2.800 (errado!)."
        ),
    },
    {
        "id": "Q18", "mod": "M04", "topic": "Mediana em Lista Bagunçada", "target_sec": 40,
        "stem": (
            "Um paciente anotou sua pressão arterial sistólica durante 6 dias: <b>14, 11, 16, 12, 18, 12</b>. "
            "Qual é a <b>mediana</b> dessas medições?"
        ),
        "svg": None,
        "cola": "Mediana: 1º <b>ORDENE</b> do menor para o maior! Se a quantidade for <b>par</b>, faça a média dos <b>2 valores do meio</b>.",
        "hint": "Coloque os 6 números em ordem crescente antes de pegar os dois centrais (o 3º e o 4º números).",
        "options": ["12", "13", "13,5", "13,8", "14"],
        "answer": 1,
        "elim": [2, 3],
        "why": (
            "<b>Passo 1:</b> Ordenando: <code>11, 12, <b>12, 14</b>, 16, 18</code>.<br>"
            "<b>Passo 2:</b> Como são 6 valores (par), a mediana é a média do 3º e 4º: <code>(12 + 14) ÷ 2 = 13</code>.<br>"
            "<b>Pegadinhas:</b> Pegar o meio sem ordenar dá <code>14</code>; pegar o valor mais repetido (12) é a <i>Moda</i>!"
        ),
    },
    {
        "id": "Q19", "mod": "M04", "topic": "Mediana em Tabela de Frequências", "target_sec": 60,
        "stem": (
            "Uma sapataria vendeu <b>25 pares</b> em uma manhã: Tam <b>37</b> (6 pares), Tam <b>38</b> (7 pares), "
            "Tam <b>39</b> (2 pares), Tam <b>40</b> (8 pares) e Tam <b>41</b> (2 pares). Qual foi o tamanho <b>mediano</b> vendido?"
        ),
        "svg": None,
        "cola": "Mediana em tabela: ache a posição central <code>(N+1)÷2</code> usando a <b>frequência acumulada</b>. Não olhe só a linha do meio da tabela!",
        "hint": "Com 25 vendas ordenadas da 1ª à 25ª, o termo exatamente do meio é o <b>13º par vendido</b>. Em qual numeração cai o 13º par?",
        "options": ["37", "38", "39", "40", "41"],
        "answer": 1,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Posição central de 25 pares: <code>(25 + 1) ÷ 2 = 13º par</code>.<br>"
            "<b>Passo 2:</b> Acumulando na ordem dos tamanhos: Tam 37 vai da 1ª à 6ª venda; Tam 38 vai da 7ª à <b>13ª venda</b> (6+7=13)!<br>"
            "Logo, o 13º par é tamanho <b>38</b>!<br>"
            "<b>Pegadinhas:</b> <code>39</code> é só o meio visual das 5 linhas; <code>40</code> é a <i>Moda</i> (mais vendida, 8 pares)."
        ),
    },
    {
        "id": "Q20", "mod": "M04", "topic": "Desvio Padrão (Regularidade)", "target_sec": 30,
        "stem": (
            "Cinco transportadoras tiveram a <b>mesma média</b> de prazo (5,0 dias), porém os seguintes desvios padrão: "
            "<b>A (0,4)</b>, <b>B (1,8)</b>, <b>C (2,4)</b>, <b>D (1,1)</b> e <b>E (3,0)</b>. "
            "Qual é a mais <b>regular e previsível</b> (menor variação)?"
        ),
        "svg": None,
        "cola": "Desvio padrão mede bagunça/espalhamento: <b>MENOR desvio padrão = mais regular, estável e confiável!</b>",
        "hint": "Quem tem desvios menores quase nunca foge muito da média de 5 dias.",
        "options": ["Transportadora A", "Transportadora B", "Transportadora C", "Transportadora D", "Transportadora E"],
        "answer": 0,
        "elim": [2, 4],
        "why": (
            "<b>Regra de Ouro:</b> Quando as médias são iguais, escolhemos a de <b>menor desvio padrão</b> para garantir regularidade e menos surpresas: <b>Transportadora A (0,4)</b>.<br>"
            "<b>Pegadinha:</b> A Transportadora E (3,0) é a mais imprevisível/bagunçada!"
        ),
    },

    # -------------------------- M05: CONJUNTOS & UNIDADES ---------------------
    {
        "id": "Q21", "mod": "M05", "topic": "Diagrama de Venn", "target_sec": 45,
        "stem": (
            "Numa academia com <b>80 alunos</b> avaliados, <b>48</b> fazem musculação, <b>35</b> fazem natação "
            "e <b>12</b> não fazem nenhuma das duas. Quantos alunos fazem <b>as duas modalidades</b>?"
        ),
        "svg": svg_venn(),
        "cola": "Venn: primeiro tire quem fica de fora (<code>Total − Nenhuma = União</code>). Depois: <b>Interseção = (A + B) − União</b>!",
        "hint": "Se 12 não fazem nada, apenas <b>68 alunos</b> praticam musculação ou natação. Mas <code>48 + 35 = 83</code> passa de 68!",
        "options": ["3 alunos", "7 alunos", "12 alunos", "13 alunos", "15 alunos"],
        "answer": 4,
        "elim": [0, 3],
        "why": (
            "<b>Passo 1:</b> Alunos dentro dos círculos: <code>80 − 12 = 68</code>.<br>"
            "<b>Passo 2:</b> Somando as duas listas: <code>48 + 35 = 83</code>.<br>"
            "<b>Passo 3:</b> A sobra foi contada duas vezes (é a interseção!): <code>83 − 68 = 15 alunos</code>.<br>"
            "<b>Pegadinha:</b> Esquecer de tirar os 12 de fora daria <code>83 − 80 = 3</code>."
        ),
    },
    {
        "id": "Q22", "mod": "M05", "topic": "Volume em m³ para Litros", "target_sec": 50,
        "stem": (
            "Um reservatório retangular mede <b>3 m × 2 m × 1,5 m</b>. Estando preenchido com água até "
            + frac(2, 3) + " de sua altura, quantos <b>litros</b> de água há nele?"
        ),
        "svg": None,
        "cola": "Volume do bloco: <code>V = C × L × H</code>. Conversão obrigatória: <b>1 m³ = 1.000 litros</b>!",
        "hint": "Calcule o volume cheio (em m³), pegue apenas 2/3 disso e depois multiplique por 1.000.",
        "options": ["6 L", "60 L", "600 L", "4.500 L", "6.000 L"],
        "answer": 4,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> Volume total = <code>3 × 2 × 1,5 = 9 m³</code>.<br>"
            "<b>Passo 2:</b> Água (2/3 da altura) = <code>9 × " + frac(2, 3) + " = 6 m³</code>.<br>"
            "<b>Passo 3:</b> Como <code>1 m³ = 1.000 L</code> → <code>6 × 1.000 = 6.000 litros</code>.<br>"
            "<b>Pegadinhas:</b> <code>600 L</code> (achar que 1 m³ = 100 L); <code>9.000 L</code> (esquecer dos 2/3)."
        ),
    },
    {
        "id": "Q23", "mod": "M05", "topic": "Unidades (cm³ = mL)", "target_sec": 35,
        "stem": (
            "Um frasco de xarope tem capacidade interna de <b>180 cm³</b>. Se uma criança toma uma dose de "
            "<b>15 mL por dia</b>, para quantos dias exatos o frasco dura?"
        ),
        "svg": None,
        "cola": "Guarde na memória: <b>1 cm³ = 1 mL</b> exatamente (e <b>1 dm³ = 1 L = 1.000 mL</b>)!",
        "hint": "Não precisa multiplicar nem dividir por potências de 10 na conversão: <code>1 cm³</code> já vale exatamente <code>1 mL</code>!",
        "options": ["1,2 dia", "12 dias", "15 dias", "18 dias", "120 dias"],
        "answer": 1,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Como <code>1 cm³ = 1 mL</code>, o frasco contém <code>180 mL</code>.<br>"
            "<b>Passo 2:</b> <code>180 ÷ 15 = 12 dias</code>.<br>"
            "<b>Pegadinha:</b> Multiplicar ou dividir por 10 achando que cm³ ≠ mL leva a <code>120</code> ou <code>1,2</code>."
        ),
    },
    {
        "id": "Q24", "mod": "M05", "topic": "Tempo Decimal vs. Horas/Minutos", "target_sec": 30,
        "stem": (
            "Um corredor completou uma maratona em <b>2,4 horas</b>. Esse tempo corresponde exatamente a:"
        ),
        "svg": None,
        "cola": "Hora não tem 100 minutos! Multiplique apenas a <b>parte decimal por 60</b>: <code>0,4 h = 0,4 × 60 min</code>.",
        "hint": "<code>2,4 h</code> significa 2 horas inteiras mais <code>0,4 de 60 minutos</code>. Elimine 2h40min!",
        "options": ["2h 04min", "2h 15min", "2h 24min", "2h 36min", "2h 40min"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Temos <code>2 horas inteiras</code> + <code>0,4 h</code>.<br>"
            "<b>Passo 2:</b> <code>0,4 × 60 = 24 minutos</code> → <b>2h 24min</b>.<br>"
            "<b>Pegadinha clássica:</b> Ler <code>2,4 h</code> como <code>2h 40min</code> (pois 40 min na verdade seriam 40/60 = 2,67 h!)."
        ),
    },
    {
        "id": "Q25", "mod": "M05", "topic": "Velocidade (km/h para m/s)", "target_sec": 40,
        "stem": (
            "Um trem viaja em linha reta a <b>180 km/h</b>. Quantos <b>metros</b> esse trem percorre em <b>10 segundos</b>?"
        ),
        "svg": None,
        "cola": "Conversão de velocidade: <b>km/h → m/s divide por 3,6</b> (m/s → km/h multiplica por 3,6). Depois: <code>Distância = Velocidade × Tempo</code>.",
        "hint": "Primeiro passe <code>180 km/h</code> para metros por segundo dividindo por <code>3,6</code>, e depois multiplique pelos 10 segundos.",
        "options": ["30 m", "50 m", "500 m", "600 m", "1.800 m"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Em m/s: <code>180 ÷ 3,6 = 50 m/s</code> (dica: 1800 ÷ 36 = 50).<br>"
            "<b>Passo 2:</b> Em 10 segundos: <code>50 × 10 = 500 metros</code>.<br>"
            "<b>Pegadinha:</b> Responder <code>50 m</code> é esquecer os 10 segundos!"
        ),
    },

    # -------------------------- M06: FUNÇÃO DO 1º GRAU & SISTEMAS -------------
    {
        "id": "Q26", "mod": "M06", "topic": "Reta no Gráfico (Zero da Função)", "target_sec": 45,
        "stem": (
            "O gráfico mostra o volume de água numa piscina sendo esvaziada em ritmo constante: no início (<code>t = 0</code>) "
            "havia <b>1.000 L</b> e após <b>4 horas</b> restavam <b>200 L</b>. Em que instante <b>t</b> desde o início ela ficará vazia?"
        ),
        "svg": svg_piscina_reta(),
        "cola": "Em função linear, a taxa é constante: <b>a = ΔV ÷ Δt</b>. Veja quantos litros saem por hora e calcule o tempo total (ou o tempo restante e some 4 h!).",
        "hint": "Se em 4 horas desceu de 1.000 para 200 (saiu 800 L), quantos litros saem <b>por hora</b>? E quanto tempo leva para esvaziar os últimos 200 L?",
        "options": ["1 hora", "4 horas", "5 horas", "6 horas", "8 horas"],
        "answer": 2,
        "elim": [1, 4],
        "why": (
            "<b>Passo 1:</b> Em 4 h saíram <code>1.000 − 200 = 800 L</code> → vazão = <code>800 ÷ 4 = 200 L/hora</code>.<br>"
            "<b>Passo 2:</b> Como faltam exatamente <code>200 L</code>, levará mais <code>1 hora</code>.<br>"
            "<b>Passo 3:</b> Instante total desde o início: <code>4 + 1 = 5 horas</code> (ou <code>1000 ÷ 200 = 5 h</code>).<br>"
            "<b>Pegadinha:</b> Responder <code>1 hora</code> (o tempo extra, e não o instante <i>t</i> desde o início!)."
        ),
    },
    {
        "id": "Q27", "mod": "M06", "topic": "Comparar Dois Planos Lineares", "target_sec": 50,
        "stem": (
            "Uma academia oferece o <b>Plano Mensal</b> (R$ 40 fixos + R$ 15 por aula extra) e o <b>Plano Livre</b> "
            "(R$ 130 fixos com aulas ilimitadas). A partir de quantas aulas extras o Plano Livre fica <b>estritamente mais barato</b>?"
        ),
        "svg": None,
        "cola": "Iguale os dois planos (<code>40 + 15x = 130</code>) para achar o <b>empate</b>. Para ficar <i>estritamente mais barato</i>, pegue o próximo inteiro acima!",
        "hint": "Ache com quantas aulas os dois planos custam os mesmos R$ 130; depois pense: se empatam nesse número, quando o Livre passa a vencer?",
        "options": ["5 aulas", "6 aulas", "7 aulas", "8 aulas", "9 aulas"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1 (Empate):</b> <code>40 + 15x = 130</code> → <code>15x = 90</code> → <code>x = 6 aulas</code>.<br>"
            "<b>Passo 2:</b> Com 6 aulas, ambos custam R$ 130! Para ficar <b>mais barato</b>, precisa de <b>7 aulas</b> (145 > 130).<br>"
            "<b>Pegadinha clássica:</b> Marcar <code>6 aulas</code> sem testar se 6 já dá vantagem ou só empate."
        ),
    },
    {
        "id": "Q28", "mod": "M06", "topic": "Ponto de Equilíbrio (Custo = Receita)", "target_sec": 45,
        "stem": (
            "O custo mensal de uma pequena gráfica é <b>C(x) = 3.200 + 4,50x</b> (em reais), onde <code>x</code> é a quantidade de apostilas produzidas. "
            "Se ela vende cada apostila por <b>R$ 12,50</b>, quantas precisa vender no mês para não ter lucro nem prejuízo?"
        ),
        "svg": None,
        "cola": "Equilíbrio financeiro = <b>Receita = Custo</b>! Cada venda contribui com a margem <code>(Preço − Custo por unidade)</code> para pagar o custo fixo.",
        "hint": "Se vende por R$ 12,50 e gasta R$ 4,50 para imprimir cada uma, sobra <b>R$ 8,00 de margem por apostila</b> para cobrir os R$ 3.200 fixos!",
        "options": ["188 apostilas", "256 apostilas", "400 apostilas", "711 apostilas", "800 apostilas"],
        "answer": 2,
        "elim": [0, 3],
        "why": (
            "<b>Passo 1:</b> <code>12,50x = 3.200 + 4,50x</code>.<br>"
            "<b>Passo 2:</b> <code>(12,50 − 4,50)x = 3.200</code> → <code>8x = 3.200</code> → <code>x = 400 apostilas</code>.<br>"
            "<b>Pegadinha:</b> Dividir <code>3.200 ÷ 12,50 = 256</code> esquece que imprimir também tem custo unitário de R$ 4,50!"
        ),
    },
    {
        "id": "Q29", "mod": "M06", "topic": "Sistema Linear 2×2", "target_sec": 55,
        "stem": (
            "Num parque, <b>2 inteiras e 3 meias-entradas</b> custam juntas <b>R$ 140,00</b>. "
            "Já <b>4 inteiras e 1 meia-entrada</b> custam juntas <b>R$ 180,00</b>. Quanto custa <b>1 inteira</b>?"
        ),
        "svg": None,
        "cola": "Para eliminar uma letra rápido sem fração: multiplique uma equação toda até o coeficiente bater com a outra e <b>subtraia</b>!",
        "hint": "Multiplique a 2ª frase por <b>3</b> (<code>12 inteiras + 3 meias = 540</code>) e subtraia a 1ª frase para sumir com as meias!",
        "options": ["R$ 20,00", "R$ 35,00", "R$ 40,00", "R$ 45,00", "R$ 60,00"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> <code>2I + 3M = 140</code> e <code>4I + 1M = 180</code>.<br>"
            "<b>Passo 2:</b> Multiplique a 2ª por 3 → <code>12I + 3M = 540</code>.<br>"
            "<b>Passo 3:</b> Subtraia a 1ª → <code>10I = 400</code> → <b>I = R$ 40,00</b> (e a meia sai R$ 20,00)."
        ),
    },
    {
        "id": "Q30", "mod": "M06", "topic": "Sistema por Substituição (Acertos e Erros)", "target_sec": 55,
        "stem": (
            "Numa prova de <b>20 questões</b>, cada acerto vale <b>+5 pontos</b> e cada erro desconta <b>2 pontos</b>. "
            "Um candidato respondeu às 20 e fez <b>65 pontos</b>. Quantas questões ele <b>acertou</b>?"
        ),
        "svg": None,
        "cola": "Monte duas equações: <code>A + E = 20</code> (Logo <code>E = 20 − A</code>) e <code>5A − 2E = 65</code> (ou faça por eliminação multiplicando a 1ª por 2 e somando!).",
        "hint": "Se ele acertasse todas as 20, faria 100 pontos. Cada erro que comete faz ele perder 5 (que deixou de ganhar) + 2 (da multa) = <b>7 pontos a menos</b>!",
        "options": ["5 questões", "12 questões", "13 questões", "15 questões", "17 questões"],
        "answer": 3,
        "elim": [0, 2],
        "why": (
            "<b>Método 1 (Sistema):</b> <code>2A + 2E = 40</code> somada com <code>5A − 2E = 65</code> dá <code>7A = 105</code> → <b>A = 15 acertos</b>!<br>"
            "<b>Atalho Olímpico:</b> De 100 pontos possíveis, faltaram <code>35 pontos</code>. Como cada erro tira <code>5 + 2 = 7 pontos</code>, houve <code>35 ÷ 7 = 5 erros</code> → <code>20 − 5 = 15 acertos</code>!"
        ),
    },

    # -------------------------- M07: FUNÇÃO DO 2º GRAU & PARÁBOLAS ------------
    {
        "id": "Q31", "mod": "M07", "topic": "Vértice (xv vs yv no Lançamento)", "target_sec": 50,
        "stem": (
            "A altura <code>h</code> (em metros) de um foguete de garrafa PET após <code>t</code> segundos é dada por "
            "<b>h(t) = −4t² + 24t</b>. Qual é a <b>altura máxima</b> atingida pelo foguete?"
        ),
        "svg": None,
        "cola": "<code>xᵥ = −b / (2a)</code> acha o <b>QUANDO</b> (tempo); para achar o <b>QUANTO</b> (altura máxima <code>yᵥ</code>), basta jogar o valor de <code>tᵥ</code> na fórmula!",
        "hint": "Primeiro ache o instante do topo <code>tᵥ = −24 ÷ (2·(−4))</code>, depois substitua esse tempo em <code>h(t)</code>.",
        "options": ["3 m", "6 m", "18 m", "36 m", "72 m"],
        "answer": 3,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1 (Quando):</b> <code>tᵥ = −24 ÷ (2·(−4)) = −24 ÷ (−8) = 3 s</code>.<br>"
            "<b>Passo 2 (Altura Máxima):</b> <code>h(3) = −4·(3²) + 24·3 = −36 + 72 = 36 metros</code>!<br>"
            "<b>Pegadinha nº 1:</b> Responder <code>3</code> (confundir <code>tᵥ</code> com <code>h_máx</code>!)."
        ),
    },
    {
        "id": "Q32", "mod": "M07", "topic": "Receita Máxima pelas Raízes", "target_sec": 60,
        "stem": (
            "Um parque vende ingressos a <b>R$ 40,00</b> e recebe <b>200 pessoas</b>/dia. Para cada <b>R$ 2,00 de desconto</b>, "
            "ganha <b>20 clientes</b> extras. Qual deve ser o <b>preço final do ingresso</b> para a receita ser máxima?"
        ),
        "svg": None,
        "cola": "Monte <code>R(x) = (Preço − 2x)·(Público + 20x)</code>. Não precisa expandir! Ache as duas raízes (onde cada parêntese zera) e tire a média: <code>xᵥ = (x₁ + x₂) ÷ 2</code>!",
        "hint": "Zere <code>40 − 2x = 0</code> (x₁ = 20) e <code>200 + 20x = 0</code> (x₂ = −10). A média dá a quantidade <code>x</code> de descontos — depois calcule o preço!",
        "options": ["R$ 5,00", "R$ 10,00", "R$ 20,00", "R$ 30,00", "R$ 35,00"],
        "answer": 3,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> <code>R(x) = (40 − 2x)(200 + 20x)</code>.<br>"
            "<b>Passo 2 (Raízes):</b> <code>x₁ = 20</code> e <code>x₂ = −10</code> → vértice <code>xᵥ = (20 + (−10)) ÷ 2 = 5 descontos</code>.<br>"
            "<b>Passo 3:</b> Preço = <code>40 − 2·(5) = R$ 30,00</code>!<br>"
            "<b>Pegadinha:</b> Responder <code>R$ 5,00</code> (que é <code>xᵥ</code>) ou <code>R$ 10,00</code> (que é só o valor do desconto!)."
        ),
    },
    {
        "id": "Q33", "mod": "M07", "topic": "Ponto de Mínimo da Parábola", "target_sec": 45,
        "stem": (
            "O custo unitário (em reais) para produzir um lote de tamanho <code>x</code> segue a curva "
            "<b>C(x) = x² − 10x + 40</b>. Qual é o <b>menor custo possível</b> por unidade?"
        ),
        "svg": svg_parabola_minimo(),
        "cola": "Em <code>ax² + bx + c</code> com <code>a &gt; 0</code>, o gráfico sorri (mínimo embaixo): <code>xᵥ = −b/(2a)</code> e mínimo = <code>C(xᵥ)</code>.",
        "hint": "Já vemos no gráfico que o mínimo acontece em <code>x = 5</code>! Basta substituir <code>x = 5</code> em <code>x² − 10x + 40</code>.",
        "options": ["R$ 5,00", "R$ 15,00", "R$ 25,00", "R$ 40,00", "R$ 65,00"],
        "answer": 1,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> <code>xᵥ = −(−10) ÷ (2·1) = 5</code>.<br>"
            "<b>Passo 2:</b> <code>C(5) = 5² − 10·5 + 40 = 25 − 50 + 40 = R$ 15,00</code>.<br>"
            "<b>Pegadinhas:</b> <code>5</code> é o lote (<i>x</i>), não o custo; <code>40</code> é apenas o custo fixo em <code>x=0</code>."
        ),
    },
    {
        "id": "Q34", "mod": "M07", "topic": "Área Máxima Encostada no Muro", "target_sec": 55,
        "stem": (
            "Um produtor tem <b>60 m de tela</b> para cercar um canteiro retangular <b>encostado em um muro reto</b> "
            "(cerca apenas 3 lados: dois lados <code>x</code> e o fundo). Qual é a <b>área máxima</b> possível?"
        ),
        "svg": svg_canteiro_muro(),
        "cola": "Se um lado é muro, <code>2x + y = 60 → y = 60 − 2x</code>! Área: <code>A(x) = x·(60 − 2x)</code>. Use as raízes para achar <code>xᵥ</code>!",
        "hint": "As raízes de <code>x·(60 − 2x) = 0</code> são <code>0</code> e <code>30</code>, logo <code>xᵥ = 15 m</code>! Ache quanto sobra para o lado <code>y</code>!",
        "options": ["15 m²", "225 m²", "300 m²", "400 m²", "450 m²"],
        "answer": 4,
        "elim": [0, 2],
        "why": (
            "<b>Passo 1:</b> <code>A(x) = x·(60 − 2x)</code> zera em <code>x = 0</code> e <code>x = 30</code> → <code>xᵥ = 15 m</code>.<br>"
            "<b>Passo 2:</b> Os dois lados <code>x</code> gastam <code>30 m</code>; sobram <code>y = 30 m</code> para o fundo paralelo ao muro!<br>"
            "<b>Passo 3:</b> <code>Área Máxima = 15 × 30 = 450 m²</code>.<br>"
            "<b>Pegadinha gigante:</b> Esquecer do muro (achar 4 lados de 15 m → <code>225 m²</code>!)."
        ),
    },
    {
        "id": "Q35", "mod": "M07", "topic": "Armadilha da Ordem em ax² + bx + c", "target_sec": 45,
        "stem": (
            "A altura de um salto ornamental segue <b>h(t) = 1,2 + 6t − 5t²</b> (em metros, <code>t</code> em segundos). "
            "Qual a altura inicial do trampolim (<code>t = 0</code>) e em qual instante o atleta atinge a altura máxima?"
        ),
        "svg": None,
        "cola": "Cuidado! <b>a</b> é sempre quem multiplica <b>t²</b> (aqui <code>a = −5</code>!), <b>b</b> multiplica <b>t</b> (<code>b = 6</code>) e <b>c</b> é o termo sozinho (<code>c = 1,2</code>).",
        "hint": "Em <code>t = 0</code> tudo que tem <code>t</code> zera (sobra o termo sozinho!). E em <code>tᵥ = −b/(2a)</code>, use <code>a = −5</code>.",
        "options": [
            "1,2 m e 0,6 s",
            "1,2 m e 1,2 s",
            "1,2 m e 2,5 s",
            "6,0 m e 0,6 s",
            "6,0 m e 1,2 s",
        ],
        "answer": 0,
        "elim": [2, 4],
        "why": (
            "<b>Passo 1:</b> Para <code>t = 0</code>: <code>h(0) = 1,2 + 0 − 0 = 1,2 m</code>.<br>"
            "<b>Passo 2:</b> Reordenando: <code>a = −5</code>, <code>b = 6</code> → <code>tᵥ = −6 ÷ (2·(−5)) = 6 ÷ 10 = 0,6 s</code>.<br>"
            "<b>Pegadinha clássica:</b> Achar que <code>a = 1,2</code> só porque veio escrito na frente!"
        ),
    },

    # -------------------------- M08: PA, PG, EXPONENCIAL & LOG ----------------
    {
        "id": "Q36", "mod": "M08", "topic": "Progressão Aritmética (Termo Geral)", "target_sec": 40,
        "stem": (
            "Para juntar dinheiro, Carla guardou <b>R$ 50</b> na 1ª semana e passou a guardar <b>R$ 15 a mais</b> que na anterior "
            "a cada nova semana (50, 65, 80...). Quanto ela depositará especificamente na <b>12ª semana</b>?"
        ),
        "svg": None,
        "cola": "Fórmula da PA: <b>aₙ = a₁ + (n − 1)·r</b>. Da 1ª semana até a 12ª são apenas <b>11 aumentos</b>, não 12!",
        "hint": "Como o valor inicial já vale para a 1ª semana, some apenas <code>(12 − 1) = 11</code> aumentos de R$ 15!",
        "options": ["R$ 165,00", "R$ 180,00", "R$ 200,00", "R$ 215,00", "R$ 230,00"],
        "answer": 3,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> <code>a₁ = 50</code>, <code>r = 15</code>, <code>n = 12</code>.<br>"
            "<b>Passo 2:</b> <code>a₁₂ = 50 + (12 − 1)·15 = 50 + 11·15 = 50 + 165 = R$ 215,00</code>.<br>"
            "<b>Pegadinha nº 1 de PA:</b> Multiplicar <code>12 × 15</code> dá <code>R$ 230,00</code> (erro clássico de não fazer <code>n − 1</code>!)."
        ),
    },
    {
        "id": "Q37", "mod": "M08", "topic": "Soma dos Termos da PA", "target_sec": 55,
        "stem": (
            "Um auditório tem <b>20 cadeiras</b> na 1ª fila, <b>24</b> na 2ª, <b>28</b> na 3ª, e assim sucessivamente, "
            "num total de <b>10 filas</b>. Quantas cadeiras o auditório possui ao todo?"
        ),
        "svg": None,
        "cola": "Soma da PA (arco-íris de Gauss): ache a última fila <code>aₙ = a₁ + (n−1)r</code> e use <b>Sₙ = " + frac("(a₁ + aₙ)·n", 2) + "</b>.",
        "hint": "Descubra quantas cadeiras tem na 10ª fila (<code>20 + 9×4</code>), depois some a 1ª com a 10ª, multiplique por 10 e divida por 2.",
        "options": ["56 cadeiras", "200 cadeiras", "380 cadeiras", "400 cadeiras", "760 cadeiras"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1 (10ª fila):</b> <code>a₁₀ = 20 + 9·4 = 56 cadeiras</code>.<br>"
            "<b>Passo 2 (Soma):</b> <code>S₁₀ = " + frac("(20 + 56)·10", 2) + " = " + frac("76·10", 2) + " = 380 cadeiras</code>.<br>"
            "<b>Pegadinhas:</b> <code>56</code> é só a última fila; <code>760</code> esquece de dividir por 2; <code>400</code> erra 9×4 por 10×4."
        ),
    },
    {
        "id": "Q38", "mod": "M08", "topic": "PG / Crescimento por Ciclos", "target_sec": 45,
        "stem": (
            "Uma cultura tinha <b>150 bactérias às 8h00</b> e sua população <b>triplica a cada 2 horas</b>. "
            "Quantas bactérias haverá às <b>14h00</b> do mesmo dia?"
        ),
        "svg": None,
        "cola": "Sempre que o enunciado dá o valor no instante <b>t = 0</b>, conte quantos períodos completos passaram e eleve: <b>Inicial × qᶜⁱᶜˡᵒˢ</b>!",
        "hint": "De 8h às 14h passam 6 horas; como triplica a cada 2 horas, quantas vezes ela vai triplicar?",
        "options": ["450", "900", "1.350", "2.700", "4.050"],
        "answer": 4,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> Tempo decorrido = <code>14 − 8 = 6 horas</code> → <code>6 ÷ 2 = 3 triplicações</code>!<br>"
            "<b>Passo 2:</b> <code>150 × 3³ = 150 × 27 = 4.050 bactérias</code> (ou passo a passo: 150 → 450 → 1.350 → <b>4.050</b>).<br>"
            "<b>Pegadinha:</b> Multiplicar por 3 só duas vezes dá <code>1.350</code>; somar em PA daria <code>900</code>."
        ),
    },
    {
        "id": "Q39", "mod": "M08", "topic": "Meia-Vida (Decaimento Exponencial)", "target_sec": 40,
        "stem": (
            "Um medicamento de massa inicial <b>480 mg</b> tem meia-vida de <b>5 horas</b> no organismo (sua massa cai pela metade a cada 5 h). "
            "Quanto restará no corpo após <b>20 horas</b>?"
        ),
        "svg": None,
        "cola": "Meia-vida fácil: veja quantos períodos cabem no tempo total e vá <b>dividindo por 2 na mão</b> passo a passo!",
        "hint": "Em 20 horas cabem <code>20 ÷ 5 = 4</code> períodos de meia-vida. Corte 480 pela metade 4 vezes seguidas!",
        "options": ["30 mg", "60 mg", "96 mg", "120 mg", "240 mg"],
        "answer": 0,
        "elim": [2, 4],
        "why": (
            "<b>Passo 1:</b> <code>20 ÷ 5 = 4 meias-vidas</code>.<br>"
            "<b>Passo 2:</b> Dividindo por 2 quatro vezes: <code>480 → 240 (5h) → 120 (10h) → 60 (15h) → <b>30 mg (20h)</b></code>!<br>"
            "<b>Pegadinha:</b> Dividir 480 direto por 4 daria <code>120 mg</code> (que é só 10 h!)."
        ),
    },
    {
        "id": "Q40", "mod": "M08", "topic": "Logaritmo (Regra do Tombo)", "target_sec": 55,
        "stem": (
            "O tempo <code>t</code> (em anos) para um investimento dobrar segue <b>1,2ᵗ = 2</b>. "
            "Usando <code>log 2 ≈ 0,30</code> e <code>log 1,2 ≈ 0,08</code>, em quantos anos ele dobrará?"
        ),
        "svg": None,
        "cola": "Incógnita no expoente que não dá mesma base? Aplique <b>log</b> dos dois lados e dê o <b>tombo</b> no expoente: <code>log(1,2ᵗ) = t · log(1,2)</code>!",
        "hint": "Com o tombo fica <code>t · 0,08 = 0,30</code>. Agora isole o <code>t</code> dividindo!",
        "options": ["1,67 anos", "2,50 anos", "3,75 anos", "5,00 anos", "6,00 anos"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> <code>log(1,2ᵗ) = log 2</code>.<br>"
            "<b>Passo 2 (Tombo):</b> <code>t · log(1,2) = log 2</code> → <code>0,08·t = 0,30</code>.<br>"
            "<b>Passo 3:</b> <code>t = " + frac("0,30", "0,08") + " = " + frac(30, 8) + " = 3,75 anos</code>."
        ),
    },

    # -------------------------- M09: GEOMETRIA PLANA --------------------------
    {
        "id": "Q41", "mod": "M09", "topic": "Pitágoras & Trio Pitagórico", "target_sec": 30,
        "stem": (
            "Uma rampa reta vence um desnível vertical de <b>5 m</b> ao longo de uma distância horizontal de <b>12 m</b>. "
            "Qual é o comprimento inclinado <code>d</code> dessa rampa?"
        ),
        "svg": svg_pitagoras_5_12(),
        "cola": "Pitágoras: <b>hip² = cat₁² + cat₂²</b>. Trios sagrados do ENEM para decorar: <b>3-4-5</b> e <b>5-12-13</b>!",
        "hint": "Os catetos são 5 e 12. Lembra do segundo trio mais famoso depois do 3-4-5?",
        "options": ["13 m", "15 m", "17 m", "30 m", "169 m"],
        "answer": 0,
        "elim": [3, 4],
        "why": (
            "<b>Pelo trio sagrado:</b> <b>5-12-13</b> → <code>d = 13 m</code> na hora!<br>"
            "<b>Conferindo na conta:</b> <code>d² = 5² + 12² = 25 + 144 = 169</code> → <code>d = √169 = 13 m</code>.<br>"
            "<b>Pegadinha:</b> Somar os catetos direto (<code>5 + 12 = 17</code>)!"
        ),
    },
    {
        "id": "Q42", "mod": "M09", "topic": "Semelhança de Triângulos", "target_sec": 45,
        "stem": (
            "No mesmo instante em que uma placa de <b>1,8 m</b> projeta sombra de <b>1,2 m</b> no chão plano, "
            "um poste projeta sombra de <b>4,0 m</b>. Qual é a altura <code>H</code> do poste?"
        ),
        "svg": svg_semelhanca_sombra(),
        "cola": "Semelhança de triângulos: <b>" + frac("Altura grande", "Sombra grande") + " = " + frac("Altura pequena", "Sombra pequena") + "</b>!",
        "hint": "Note que a altura da placa (1,8) é <b>1,5 vez</b> a sua sombra (1,2). Logo, a altura do poste também será 1,5 vez a sombra dele!",
        "options": ["2,7 m", "4,6 m", "5,8 m", "6,0 m", "7,2 m"],
        "answer": 3,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> <code>" + frac("H", "4,0") + " = " + frac("1,8", "1,2") + "</code>.<br>"
            "<b>Passo 2:</b> Como <code>1,8 ÷ 1,2 = 1,5</code>, temos <code>H = 4,0 × 1,5 = 6,0 metros</code>!<br>"
            "<b>Pegadinha:</b> Somar a diferença (<code>4,0 + 0,6 = 4,6</code>) em vez de usar proporção multiplicativa."
        ),
    },
    {
        "id": "Q43", "mod": "M09", "topic": "Pegadinha da Calçada / Moldura", "target_sec": 50,
        "stem": (
            "Uma piscina retangular de <b>8 m × 5 m</b> receberá uma calçada de pedra de <b>1 m de largura em toda a sua volta</b>. "
            "Qual será a área ocupada <b>apenas pela calçada</b>?"
        ),
        "svg": svg_calcada(),
        "cola": "Borda em volta de tudo: soma <b>2 × largura</b> em cada dimensão (aparece na esquerda E direita, cima E baixo)! Depois: <code>Área externa − Área interna</code>.",
        "hint": "Não some +1 nas medidas externas — a calçada aumenta 1 m de um lado <b>E</b> 1 m do outro (fica <code>8 + 2</code> por <code>5 + 2</code>)!",
        "options": ["14 m²", "26 m²", "30 m²", "54 m²", "70 m²"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> Retângulo externo = <code>(8 + 1 + 1) × (5 + 1 + 1) = 10 × 7 = 70 m²</code>.<br>"
            "<b>Passo 2:</b> Piscina = <code>8 × 5 = 40 m²</code>.<br>"
            "<b>Passo 3:</b> Só a calçada = <code>70 − 40 = 30 m²</code>.<br>"
            "<b>Pegadinhas clássicas:</b> Somar +1 uma vez só dá <code>14 m²</code>; calcular 2×(8+5)=26 esquece os 4 quadradinhos de canto (4×1=4)!"
        ),
    },
    {
        "id": "Q44", "mod": "M09", "topic": "Círculo (Armadilha do Diâmetro)", "target_sec": 50,
        "stem": (
            "Uma praça circular tem <b>diâmetro de 20 m</b>. Para cercá-la com <b>3 voltas</b> de arame e gramar toda a superfície "
            "(use <code>π = 3</code>), quantos metros de arame e m² de grama são necessários, respectivamente?"
        ),
        "svg": None,
        "cola": "<b>Diâmetro é o DOBRO do raio (R = D ÷ 2)!</b> Contorno/arame: <code>C = 2πR</code>; Piso/grama: <code>A = πR²</code>.",
        "hint": "O primeiro passo é dividir o diâmetro ao meio para achar <b>R = 10 m</b>! Só depois aplique <code>2πR</code> (× 3 voltas) e <code>πR²</code>.",
        "options": [
            "60 m e 300 m²",
            "180 m e 300 m²",
            "180 m e 1.200 m²",
            "360 m e 600 m²",
            "360 m e 1.200 m²",
        ],
        "answer": 1,
        "elim": [3, 4],
        "why": (
            "<b>Passo 1 (Raio!):</b> <code>D = 20 m → R = 10 m</code>.<br>"
            "<b>Passo 2 (Arame):</b> 1 volta = <code>2·π·R = 2·3·10 = 60 m</code> → 3 voltas = <code>180 m</code>.<br>"
            "<b>Passo 3 (Grama):</b> <code>A = π·R² = 3·10² = 300 m²</code>.<br>"
            "<b>Pegadinha nº 1:</b> Usar R = 20 leva a <code>360 m</code> e <code>1.200 m²</code>!"
        ),
    },
    {
        "id": "Q45", "mod": "M09", "topic": "Área do Hexágono Regular", "target_sec": 55,
        "stem": (
            "Um quiosque tem piso no formato de um <b>hexágono regular</b> de lado <b>L = 4 m</b>. "
            "Qual é a área total desse piso? (Use <code>√3 ≈ 1,7</code>)"
        ),
        "svg": svg_hexagono(),
        "cola": "Hexágono regular = <b>6 triângulos equiláteros</b>! Logo: <code>Área = 6 × " + frac("L²√3", 4) + "</code>.",
        "hint": "Calcule a área de 1 triângulo equilátero de lado 4 (o 4² corta lindo com o 4 de baixo!) e depois multiplique por 6.",
        "options": ["6,8 m²", "13,6 m²", "20,4 m²", "27,2 m²", "40,8 m²"],
        "answer": 4,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1 (1 triângulo):</b> <code>" + frac("4²·√3", 4) + " = " + frac("16·1,7", 4) + " = 4 × 1,7 = 6,8 m²</code>.<br>"
            "<b>Passo 2 (Hexágono = 6 triângulos):</b> <code>6 × 6,8 = 40,8 m²</code>!<br>"
            "<b>Pegadinhas:</b> <code>6,8</code> é só 1 triângulo; <code>20,4</code> esqueceu de elevar o 4 ao quadrado."
        ),
    },

    # -------------------------- M10: GEOMETRIA ESPACIAL -----------------------
    {
        "id": "Q46", "mod": "M10", "topic": "Volume do Cilindro em Litros", "target_sec": 50,
        "stem": (
            "Uma lata cilíndrica de tinta tem <b>diâmetro da base = 20 cm</b> e <b>altura = 30 cm</b>. "
            "Usando <code>π = 3</code>, qual é a capacidade da lata, em <b>litros</b>?"
        ),
        "svg": None,
        "cola": "Figura RETA (Cilindro): <b>V = πR² · h</b> (com R = metade do diâmetro!). E lembre: <code>1.000 cm³ = 1 Litro</code>.",
        "hint": "Cuidado duplo: passe o diâmetro 20 para raio <b>R = 10 cm</b>, ache o volume em cm³ e divida por 1.000!",
        "options": ["1,8 L", "3,0 L", "9,0 L", "18,0 L", "36,0 L"],
        "answer": 2,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> <code>D = 20 cm → R = 10 cm</code>.<br>"
            "<b>Passo 2:</b> <code>V = 3 · 10² · 30 = 3 · 100 · 30 = 9.000 cm³</code>.<br>"
            "<b>Passo 3:</b> Dividindo por 1.000: <code>9,0 litros</code>!<br>"
            "<b>Pegadinha:</b> Usar R = 20 explode o resultado em 4× → <code>36 L</code>!"
        ),
    },
    {
        "id": "Q47", "mod": "M10", "topic": "Volume do Cone (Tem Bico ÷ 3)", "target_sec": 45,
        "stem": (
            "Uma taça de festa em formato de <b>cone circular reto</b> tem raio da boca igual a <b>4 cm</b> e altura igual a <b>10 cm</b>. "
            "Usando <code>π = 3</code>, qual é o volume máximo de suco que cabe na taça?"
        ),
        "svg": None,
        "cola": "Figura PONTUDA / com BICO (Cone e Pirâmide): sempre tem que <b>DIVIDIR POR 3</b>! Logo <b>V = " + frac("πR²·h", 3) + "</b>.",
        "hint": "Monte a fração com <code>π = 3</code> em cima e o <code>3</code> embaixo — eles se cancelam na hora!",
        "options": ["40 cm³", "80 cm³", "120 cm³", "160 cm³", "480 cm³"],
        "answer": 3,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> <code>V = " + frac("π·R²·h", 3) + " = " + frac("3 · 4² · 10", 3) + "</code>.<br>"
            "<b>Passo 2:</b> Cortando 3 com 3: <code>V = 16 × 10 = 160 cm³</code>.<br>"
            "<b>Pegadinha clássica:</b> Esquecer de dividir por 3 dá o volume do cilindro (<code>480 cm³</code>)!"
        ),
    },
    {
        "id": "Q48", "mod": "M10", "topic": "Volume da Esfera", "target_sec": 45,
        "stem": (
            "Uma boia esférica maciça tem <b>raio R = 6 dm</b>. Usando <code>π = 3</code>, qual é o seu volume em <b>dm³</b>?"
        ),
        "svg": None,
        "cola": "Esfera: Área da casca = <code>4πR²</code>; Volume = <b>" + frac(4, 3) + " πR³</b> (volume é sempre R ao cubo!).",
        "hint": "Em <code>" + frac(4, 3) + " × 3 × 6³</code>, o 3 de baixo corta com o <code>π = 3</code>, restando só <code>4 × 6³</code>!",
        "options": ["108 dm³", "216 dm³", "288 dm³", "432 dm³", "864 dm³"],
        "answer": 4,
        "elim": [0, 2],
        "why": (
            "<b>Passo 1:</b> <code>V = " + frac(4, 3) + " · 3 · 6³</code>.<br>"
            "<b>Passo 2:</b> Corta o 3 e calcula <code>6³ = 216</code> → <code>V = 4 × 216 = 864 dm³</code>.<br>"
            "<b>Pegadinha:</b> Usar R² no lugar de R³ calcula a <i>Área</i> da superfície (<code>432</code>)!"
        ),
    },
    {
        "id": "Q49", "mod": "M10", "topic": "Planificação do Cilindro", "target_sec": 40,
        "stem": (
            "O rótulo lateral de uma lata cilíndrica, ao ser desenrolado plano na mesa, formou um retângulo de "
            "<b>30 cm de largura</b> por <b>10 cm de altura</b>. Qual é o <b>raio R</b> da base dessa lata? (Use <code>π = 3</code>)"
        ),
        "svg": svg_rotulo_cilindro(),
        "cola": "Ao fechar o retângulo, a largura de 30 cm abraça toda a circunferência da tampa: <b>Largura = 2πR</b>!",
        "hint": "Iguale <code>2 · π · R = 30</code> com <code>π = 3</code> para achar o raio.",
        "options": ["3 cm", "5 cm", "10 cm", "15 cm", "30 cm"],
        "answer": 1,
        "elim": [0, 4],
        "why": (
            "<b>Passo 1:</b> A largura do rótulo é o contorno do círculo: <code>2 · π · R = 30</code>.<br>"
            "<b>Passo 2:</b> Com <code>π = 3</code> → <code>6R = 30</code> → <b>R = 5 cm</b>!<br>"
            "<b>Pegadinha:</b> Dividir 30 só por π (= 10 cm) acha o <i>diâmetro</i>, não o raio!"
        ),
    },
    {
        "id": "Q50", "mod": "M10", "topic": "Projeções Ortogonais (Vistas)", "target_sec": 45,
        "stem": (
            "A peça abaixo foi montada com cubos unitários idênticos. Quando o observador olha exatamente "
            "de <b>FRENTE</b> (na direção da seta), quantos quadrados de altura ele vê em cada coluna, da <b>esquerda para a direita</b>?"
        ),
        "svg": svg_cubos_vistas(),
        "cola": "Projeção Ortogonal (Vista Frontal): 'amasse' tudo para a frente — cada coluna mostra a <b>maior altura</b> que existir nela (seja na frente ou lá atrás!).",
        "hint": "Olhe coluna por coluna da esquerda para direita: a coluna da esquerda tem uma torre alta atrás! Qual é a altura máxima de cada uma das 3 colunas?",
        "options": [
            "3, 2 e 1",
            "1, 2 e 1 (só a fileira da frente)",
            "1, 2 e 3 (da direita para esquerda)",
            "3, 0 e 1 (só a fileira de trás)",
            "2, 3 e 1",
        ],
        "answer": 0,
        "elim": [1, 3],
        "why": (
            "<b>Passo 1:</b> Coluna da esquerda: 1 cubo na frente e torre de <b>3</b> atrás → vê altura <b>3</b>!<br>"
            "<b>Passo 2:</b> Coluna do meio: torre de <b>2</b> na frente e nada atrás → vê altura <b>2</b>!<br>"
            "<b>Passo 3:</b> Coluna da direita: <b>1</b> na frente e <b>1</b> atrás → vê altura <b>1</b>!<br>"
            "Logo, a silhueta frontal da esquerda para a direita é <b>3, 2 e 1</b>."
        ),
    },

    # -------------------------- M11: TRIGONOMETRIA & ANALÍTICA ----------------
    {
        "id": "Q51", "mod": "M11", "topic": "SOH-CAH-TOA (Seno)", "target_sec": 40,
        "stem": (
            "Uma rampa de acesso tem <b>8 m de comprimento</b> inclinado e faz <b>30°</b> com o chão horizontal. "
            "Qual altura vertical <code>h</code> ela vence? (Dados: <code>sen 30° = 0,5</code>; <code>cos 30° = 0,87</code>; <code>tan 30° = 0,58</code>)"
        ),
        "svg": svg_rampa_30(),
        "cola": "<b>SOH: sen θ = CO / Hip</b>! Primeiro descubra onde o lado pedido está em relação ao ângulo: em frente (oposto) ou encostado (adjacente)?",
        "hint": "A altura <code>h</code> está do <b>outro lado (Cateto Oposto)</b> ao ângulo de 30°, e 8 m é o maior lado (<b>Hipotenusa</b>). Use SOH!",
        "options": ["4,0 m", "4,64 m", "6,96 m", "9,20 m", "16,0 m"],
        "answer": 0,
        "elim": [3, 4],
        "why": (
            "<b>Passo 1:</b> Temos CO (<i>h</i>) e Hip (8 m) → use <code>sen 30° = h / 8</code>.<br>"
            "<b>Passo 2:</b> <code>0,5 = h / 8</code> → <code>h = 8 × 0,5 = 4,0 metros</code>.<br>"
            "<b>Pegadinha:</b> Usar cosseno (<code>6,96 m</code>) calcula o chão horizontal, não a altura!"
        ),
    },
    {
        "id": "Q52", "mod": "M11", "topic": "SOH-CAH-TOA (Tangente)", "target_sec": 45,
        "stem": (
            "Um observador parado no chão a <b>10 m</b> da base de uma torre enxerga o topo sob ângulo de elevação de <b>60°</b>. "
            "Qual é a altura aproximada da torre? (Dados: <code>sen 60° = 0,87</code>; <code>cos 60° = 0,50</code>; <code>tan 60° = 1,73</code>)"
        ),
        "svg": None,
        "cola": "<b>TOA: tan θ = CO / CA</b>! Quando o problema envolve os dois catetos (altura vertical e chão horizontal) sem a hipotenusa, é sempre Tangente!",
        "hint": "O chão de 10 m é o Cateto Adjacente e a altura é o Cateto Oposto — nenhuma hipotenusa foi dada!",
        "options": ["5,0 m", "5,8 m", "8,7 m", "10,0 m", "17,3 m"],
        "answer": 4,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> <code>tan 60° = H / 10</code>.<br>"
            "<b>Passo 2:</b> <code>1,73 = H / 10</code> → <b>H = 17,3 metros</b>.<br>"
            "<b>Pegadinha:</b> Multiplicar por <code>sen 60°</code> (8,7 m) só funcionaria se 10 m fosse a linha inclinada até o topo!"
        ),
    },
    {
        "id": "Q53", "mod": "M11", "topic": "Função Periódica (Roda-Gigante)", "target_sec": 45,
        "stem": (
            "A altura de uma cabine de roda-gigante (em metros) após <code>t</code> minutos segue "
            "<b>h(t) = 20 − 16·cos(" + frac("π", 5) + "·t)</b>. Qual a <b>altura máxima</b> atingida e o tempo de <b>1 volta completa</b>?"
        ),
        "svg": None,
        "cola": "Em <code>A + B·cos(c·t)</code>: <code>sen</code> e <code>cos</code> só vão de <b>−1 até +1</b>! Logo Máx = <b>A + |B|</b> e Período = <b>2π / |c|</b>.",
        "hint": "Como há um sinal de menos na frente do 16, o máximo acontece quando o cosseno vale <b>−1</b> (menos com menos dá mais!).",
        "options": [
            "16 m e 10 min",
            "20 m e 5 min",
            "36 m e 5 min",
            "36 m e 10 min",
            "36 m e 20 min",
        ],
        "answer": 3,
        "elim": [0, 1],
        "why": (
            "<b>Altura Máxima:</b> <code>cos = −1</code> → <code>20 − 16·(−1) = 20 + 16 = 36 metros</code>.<br>"
            "<b>Período (1 volta):</b> <code>T = 2π ÷ (π/5) = 2 × 5 = 10 minutos</code>.<br>"
            "<b>Pegadinha:</b> Fazer <code>π ÷ c</code> esquece do 2 na fórmula do período (daria 5 min)!"
        ),
    },
    {
        "id": "Q54", "mod": "M11", "topic": "Distância Entre Pontos (Analítica)", "target_sec": 35,
        "stem": (
            "Num mapa cartesiano cuja escala tem 1 unidade = 1 km, uma ambulância está em <b>A(2, 1)</b> "
            "e o acidente está em <b>B(8, 9)</b>. Qual é a distância em linha reta entre eles?"
        ),
        "svg": svg_analitica_ab(),
        "cola": "Distância no plano é só Pitágoras disfarçado: <b>d = √(Δx² + Δy²)</b>!",
        "hint": "<code>Δx = 8 − 2 = 6</code> e <code>Δy = 9 − 1 = 8</code>. Lembra do trio 6-8-10 (dobro do 3-4-5)?",
        "options": ["10,0 km", "14,0 km", "20,0 km", "48,0 km", "100,0 km"],
        "answer": 0,
        "elim": [3, 4],
        "why": (
            "<b>Passo 1:</b> <code>Δx = 8 − 2 = 6</code>; <code>Δy = 9 − 1 = 8</code>.<br>"
            "<b>Passo 2:</b> <code>d = √(6² + 8²) = √(36 + 64) = √100 = 10 km</code> (trio 3-4-5 multiplicado por 2!).<br>"
            "<b>Pegadinha:</b> Somar <code>6 + 8 = 14</code> calcula o caminho pelas esquinas (quarteirões), não em linha reta!"
        ),
    },
    {
        "id": "Q55", "mod": "M11", "topic": "Equação da Circunferência (Antena)", "target_sec": 35,
        "stem": (
            "A cobertura de uma antena Wi-Fi é descrita pela equação <b>(x − 4)² + (y + 3)² = 36</b> (em metros). "
            "Quais são o centro da antena e seu raio máximo de alcance?"
        ),
        "svg": None,
        "cola": "<code>(x − x₀)² + (y − y₀)² = R²</code> → para ler o centro, <b>INVERTA os sinais</b> dos parênteses! E o número da direita é <b>R²</b> (tire a raiz!).",
        "hint": "Troque −4 por +4 e +3 por −3 para achar o centro; depois tire a raiz quadrada de 36 para achar o raio!",
        "options": [
            "Centro (4, −3) e R = 6 m",
            "Centro (−4, 3) e R = 6 m",
            "Centro (4, −3) e R = 36 m",
            "Centro (−4, 3) e R = 36 m",
            "Centro (4, 3) e R = 18 m",
        ],
        "answer": 0,
        "elim": [3, 4],
        "why": (
            "<b>Centro:</b> Invertemos os sinais → <b>(4, −3)</b>.<br>"
            "<b>Raio:</b> <code>R² = 36</code> → <code>R = √36 = 6 m</code>.<br>"
            "<b>Pegadinha dupla:</b> Esquecer de inverter o sinal OU esquecer de tirar a raiz (responder R = 36)."
        ),
    },

    # -------------------------- M12: COMBINATÓRIA & PROBABILIDADE -------------
    {
        "id": "Q56", "mod": "M12", "topic": "PFC (Senhas com Algarismos Distintos)", "target_sec": 35,
        "stem": (
            "Um cadeado digital exige uma senha de <b>3 algarismos distintos</b> escolhidos dentre <b>{1, 2, 3, 4, 5, 6}</b>. "
            "Quantas senhas diferentes podem ser criadas?"
        ),
        "svg": None,
        "cola": "Teste da Ordem: trocar a ordem de 123 para 321 muda a senha? <b>SIM!</b> Então <b>NÃO divide</b> por fatorial — apenas multiplique as vagas!",
        "hint": "A 1ª vaga tem 6 opções. Como pediu <b>distintos</b> (sem repetir), a 2ª vaga cai para 5 e a 3ª cai para 4!",
        "options": ["15 senhas", "20 senhas", "30 senhas", "120 senhas", "216 senhas"],
        "answer": 3,
        "elim": [0, 2],
        "why": (
            "<b>Passo 1:</b> A ordem importa (123 ≠ 321), logo usa PFC / Arranjo.<br>"
            "<b>Passo 2:</b> <code>6 × 5 × 4 = 120 senhas</code>.<br>"
            "<b>Pegadinhas:</b> Dividir por 6 (→ <code>20</code>) como se fosse comissão; usar <code>6×6×6 = 216</code> ignora a palavra <i>distintos</i>!"
        ),
    },
    {
        "id": "Q57", "mod": "M12", "topic": "Combinação (A Ordem NÃO Importa)", "target_sec": 45,
        "stem": (
            "Um professor vai formar uma comissão de <b>3 alunos</b> escolhidos entre <b>7 voluntários</b>. "
            "De quantas maneiras diferentes essa comissão pode ser formada?"
        ),
        "svg": None,
        "cola": "Comissão / Dupla / Time: escolher (Ana, Bia, Caio) é a mesma coisa que (Caio, Bia, Ana)? <b>Ordem NÃO importa → Combinação (multiplica as vagas e DIVIDE por p!)</b>.",
        "hint": "Multiplique 3 vagas (<code>7 × 6 × 5</code>) e depois divida pelas repetições da ordem (<code>3! = 3 × 2 × 1 = 6</code>).",
        "options": ["18", "21", "35", "70", "210"],
        "answer": 2,
        "elim": [0, 1],
        "why": (
            "<b>Passo 1:</b> Em comissão a ordem não importa → Combinação.<br>"
            "<b>Passo 2:</b> <code>" + frac("7 × 6 × 5", "3 × 2 × 1") + " = " + frac(210, 6) + " = 35 comissões</code>!<br>"
            "<b>Pegadinha:</b> Esquecer de dividir por 3! (= 6) dá <code>210</code>."
        ),
    },
    {
        "id": "Q58", "mod": "M12", "topic": "Probabilidade Condicional ('Sabendo que...')", "target_sec": 40,
        "stem": (
            "Numa caixa há <b>30 cartões</b>: 18 de matemática (6 marcados como 'difíceis') e 12 de física (3 'difíceis'). "
            "Sorteando um cartão ao acaso e <b>sabendo que ele é de matemática</b>, qual a probabilidade de ser 'difícil'?"
        ),
        "svg": None,
        "cola": "Probabilidade Condicional ('<b>sabendo que...</b>', '<b>dado que...</b>'): a condição <b>encolhe o denominador</b> para apenas o grupo avisado!",
        "hint": "Esqueça os cartões de física! Se já sabemos que saiu Matemática, quantos cartões de Matemática existem ao todo?",
        "options": [frac(1, 6), frac(1, 5), frac(1, 4), frac(3, 10), frac(1, 3)],
        "answer": 4,
        "elim": [0, 2],
        "why": (
            "<b>Passo 1:</b> Novo universo (denominador encolhido): apenas os <b>18 cartões de matemática</b>.<br>"
            "<b>Passo 2:</b> Favoráveis dentro dele: <b>6</b> difíceis.<br>"
            "<b>Passo 3:</b> <code>P = " + frac(6, 18) + " = " + frac(1, 3) + "</code>!<br>"
            "<b>Pegadinha nº 1:</b> Usar 30 embaixo (<code>6/30 = 1/5</code>) ignora a informação condicional!"
        ),
    },
    {
        "id": "Q59", "mod": "M12", "topic": "Regra do 'E' Sem Reposição", "target_sec": 45,
        "stem": (
            "Uma gaveta tem <b>4 meias brancas</b> e <b>6 meias pretas</b> soltas. Retirando 2 meias seguidas <b>sem reposição</b>, "
            "qual é a probabilidade de <b>ambas serem brancas</b>?"
        ),
        "svg": None,
        "cola": "Regra do <b>'E'</b> (1ª branca E 2ª branca): <b>MULTIPLICA</b>! Sem reposição: o numerador E o total de baixo <b>diminuem em 1</b> na 2ª retirada!",
        "hint": "Na 1ª pegada são 4 brancas em 10 meias (<code>4/10</code>). Como você não devolveu a meia, na 2ª só restam <b>3 brancas em 9 meias</b>!",
        "options": [frac(3, 25), frac(2, 15), frac(4, 25), frac(2, 5), frac(11, 15)],
        "answer": 1,
        "elim": [3, 4],
        "why": (
            "<b>Passo 1:</b> 1ª meia branca: <code>" + frac(4, 10) + "</code>.<br>"
            "<b>Passo 2:</b> 2ª meia branca (sem reposição!): <code>" + frac(3, 9) + " = " + frac(1, 3) + "</code>.<br>"
            "<b>Passo 3:</b> Multiplica: <code>" + frac(4, 10) + " × " + frac(3, 9) + " = " + frac(12, 90) + " = " + frac(2, 15) + "</code>!<br>"
            "<b>Pegadinha:</b> Com reposição daria <code>4/10 × 4/10 = 4/25</code>."
        ),
    },
    {
        "id": "Q60", "mod": "M12", "topic": "Atalho 'Pelo Menos 1'", "target_sec": 40,
        "stem": (
            "Ao lançar um dado comum de 6 faces <b>2 vezes seguidas</b>, qual a probabilidade de sair "
            "<b>pelo menos um</b> número par?"
        ),
        "svg": None,
        "cola": "Atalho de ouro: <b>P(pelo menos 1) = 1 − P(NENHUM)</b>! É muito mais rápido calcular o único caso contrário (nenhum par = ímpar E ímpar)!",
        "hint": "O único jeito de falhar é tirar <b>ímpar nos dois dados</b> (<code>50% × 50%</code>). Tire isso de 100%!",
        "options": ["25%", "50%", "66,7%", "75%", "100%"],
        "answer": 3,
        "elim": [1, 4],
        "why": (
            "<b>Passo 1 (Caso contrário):</b> Chance de ímpar num dado = <code>3/6 = 1/2</code>.<br>"
            "<b>Passo 2:</b> Nenhum par (Ímpar E Ímpar) = <code>" + frac(1, 2) + " × " + frac(1, 2) + " = " + frac(1, 4) + " = 25%</code>.<br>"
            "<b>Passo 3:</b> <code>P(pelo menos 1 par) = 100% − 25% = 75%</code>!<br>"
            "<b>Pegadinha clássica:</b> Somar <code>50% + 50% = 100%</code> (regra do OU sem descontar quando os dois dão par!)."
        ),
    },
]


def verify_questions():
    """Verifica estrutura, unicidade, SVGs e consistência matemática de todas as 60 questões."""
    import math
    from fractions import Fraction

    assert len(QUESTIONS) == 60, f"Esperadas 60 questões, encontradas {len(QUESTIONS)}"
    mod_ids = {m["id"] for m in MODULES}
    counts = {m["id"]: 0 for m in MODULES}
    seen_ids = set()
    ans_dist = {i: 0 for i in range(5)}

    for idx, q in enumerate(QUESTIONS, start=1):
        expected_id = f"Q{idx:02d}"
        assert q["id"] == expected_id, f"ID esperado {expected_id}, veio {q['id']}"
        assert q["id"] not in seen_ids
        seen_ids.add(q["id"])
        assert q["mod"] in mod_ids, f"Módulo inválido em {q['id']}"
        counts[q["mod"]] += 1

        opts = q["options"]
        assert len(opts) == 5, f"{q['id']} não tem 5 opções"
        assert len(set(opts)) == 5, f"{q['id']} possui opções duplicadas: {opts}"
        ans = q["answer"]
        assert 0 <= ans < 5, f"{q['id']} gabarito inválido: {ans}"
        elim = q["elim"]
        assert len(elim) == 2 and len(set(elim)) == 2, f"{q['id']} elim inválido: {elim}"
        assert ans not in elim, f"{q['id']} elimina a própria resposta correta!"
        ans_dist[ans] += 1

        if q["svg"] is not None:
            s = q["svg"]
            assert s.startswith("<svg ") and s.endswith("</svg>"), f"SVG malformado em {q['id']}"
            assert 'viewBox="' in s, f"SVG sem viewBox em {q['id']}"

    for mid, c in counts.items():
        assert c == 5, f"Módulo {mid} tem {c} questões (esperado 5)"

    # Verificação aritmética explícita questão por questão (Q01–Q60)
    assert 40 - 3 * (-4) + 18 // 3 == 58 and "58" in QUESTIONS[0]["options"][QUESTIONS[0]["answer"]]
    assert Fraction(3, 4) - Fraction(1, 3) == Fraction(5, 12) and "5" in QUESTIONS[1]["options"][QUESTIONS[1]["answer"]]
    assert 12 / Fraction(3, 4) == 16 and "16" in QUESTIONS[2]["options"][QUESTIONS[2]["answer"]]
    assert abs((15_000_000 / 6_000) - 2.5e3) < 1e-6 and "2,5 × 10³" == QUESTIONS[3]["options"][QUESTIONS[3]["answer"]]
    assert (260 - 60) / 40 == 5 and "5 horas" == QUESTIONS[4]["options"][QUESTIONS[4]["answer"]]

    assert 5000 * 9000 / (6000 + 9000) == 3000 and "3.000" in QUESTIONS[5]["options"][QUESTIONS[5]["answer"]]
    assert (80 * 3) / 120 == 2.0 and "2,0 h" == QUESTIONS[6]["options"][QUESTIONS[6]["answer"]]
    assert 3 * Fraction(4, 6) * Fraction(3600, 1200) == 6 and "6,0 h" == QUESTIONS[7]["options"][QUESTIONS[7]["answer"]]
    assert (8 * 250_000) / 100_000 == 20 and "20 km" == QUESTIONS[8]["options"][QUESTIONS[8]["answer"]]
    assert 15 * (200 / 100) ** 2 == 60 and "60 m²" == QUESTIONS[9]["options"][QUESTIONS[9]["answer"]]

    assert 800 * (1 - 0.15) == 680 and "680" in QUESTIONS[10]["options"][QUESTIONS[10]["answer"]]
    assert round(1.20 * 0.80, 4) == 0.96 and "4% mais barato" == QUESTIONS[11]["options"][QUESTIONS[11]["answer"]]
    assert (250 - 200) / 200 == 0.25 and "25%" == QUESTIONS[12]["options"][QUESTIONS[12]["answer"]]
    assert 1500 / 1.25 == 1200 and "1.200" in QUESTIONS[13]["options"][QUESTIONS[13]["answer"]]
    assert round(1000 * 1.1 ** 2 - (1000 + 2 * 100), 2) == 10.0 and "10,00" in QUESTIONS[14]["options"][QUESTIONS[14]["answer"]]

    assert (11 - 5) * 100 == 600 and "600 garrafas" == QUESTIONS[15]["options"][QUESTIONS[15]["answer"]]
    assert (3 * 1200 + 5 * 2000 + 2 * 5200) / 10 == 2400 and "2.400" in QUESTIONS[16]["options"][QUESTIONS[16]["answer"]]
    s18 = sorted([14, 11, 16, 12, 18, 12])
    assert (s18[2] + s18[3]) / 2 == 13 and "13" == QUESTIONS[17]["options"][QUESTIONS[17]["answer"]]
    sizes19 = [37]*6 + [38]*7 + [39]*2 + [40]*8 + [41]*2
    assert len(sizes19) == 25 and sizes19[12] == 38 and "38" == QUESTIONS[18]["options"][QUESTIONS[18]["answer"]]
    assert min(2.4, 1.8, 0.4, 1.1, 3.0) == 0.4 and "A" in QUESTIONS[19]["options"][QUESTIONS[19]["answer"]]

    assert (48 + 35) - (80 - 12) == 15 and "15 alunos" == QUESTIONS[20]["options"][QUESTIONS[20]["answer"]]
    assert (3 * 2 * 1.5) * Fraction(2, 3) * 1000 == 6000 and "6.000 L" == QUESTIONS[21]["options"][QUESTIONS[21]["answer"]]
    assert 180 / 15 == 12 and "12 dias" == QUESTIONS[22]["options"][QUESTIONS[22]["answer"]]
    assert int((2.4 - 2) * 60 + 0.5) == 24 and "2h 24min" == QUESTIONS[23]["options"][QUESTIONS[23]["answer"]]
    assert (180 / 3.6) * 10 == 500 and "500 m" == QUESTIONS[24]["options"][QUESTIONS[24]["answer"]]

    assert 1000 / ((1000 - 200) / 4) == 5 and "5 horas" == QUESTIONS[25]["options"][QUESTIONS[25]["answer"]]
    assert (130 - 40) / 15 == 6 and "7 aulas" == QUESTIONS[26]["options"][QUESTIONS[26]["answer"]]
    assert 3200 / (12.50 - 4.50) == 400 and "400 apostilas" == QUESTIONS[27]["options"][QUESTIONS[27]["answer"]]
    assert 2 * 40 + 3 * 20 == 140 and 4 * 40 + 20 == 180 and "40,00" in QUESTIONS[28]["options"][QUESTIONS[28]["answer"]]
    assert 15 + 5 == 20 and 5 * 15 - 2 * 5 == 65 and "15 questões" == QUESTIONS[29]["options"][QUESTIONS[29]["answer"]]

    tv31 = -24 / (2 * (-4))
    assert tv31 == 3 and (-4 * tv31**2 + 24 * tv31) == 36 and "36 m" == QUESTIONS[30]["options"][QUESTIONS[30]["answer"]]
    xv32 = (20 + (-10)) / 2
    assert 40 - 2 * xv32 == 30 and "30,00" in QUESTIONS[31]["options"][QUESTIONS[31]["answer"]]
    assert (5**2 - 10 * 5 + 40) == 15 and "15,00" in QUESTIONS[32]["options"][QUESTIONS[32]["answer"]]
    assert 15 * (60 - 2 * 15) == 450 and "450 m²" == QUESTIONS[33]["options"][QUESTIONS[33]["answer"]]
    assert round(-6 / (2 * (-5)), 2) == 0.6 and "1,2 m e 0,6 s" == QUESTIONS[34]["options"][QUESTIONS[34]["answer"]]

    assert 50 + (12 - 1) * 15 == 215 and "215,00" in QUESTIONS[35]["options"][QUESTIONS[35]["answer"]]
    a10 = 20 + 9 * 4
    assert ((20 + a10) * 10) / 2 == 380 and "380 cadeiras" == QUESTIONS[36]["options"][QUESTIONS[36]["answer"]]
    assert 150 * (3 ** ((14 - 8) // 2)) == 4050 and "4.050" == QUESTIONS[37]["options"][QUESTIONS[37]["answer"]]
    assert 480 / (2 ** (20 // 5)) == 30 and "30 mg" == QUESTIONS[38]["options"][QUESTIONS[38]["answer"]]
    assert 0.30 / 0.08 == 3.75 and "3,75 anos" == QUESTIONS[39]["options"][QUESTIONS[39]["answer"]]

    assert math.hypot(5, 12) == 13 and "13 m" == QUESTIONS[40]["options"][QUESTIONS[40]["answer"]]
    assert 4.0 * (1.8 / 1.2) == 6.0 and "6,0 m" == QUESTIONS[41]["options"][QUESTIONS[41]["answer"]]
    assert (8 + 2) * (5 + 2) - 8 * 5 == 30 and "30 m²" == QUESTIONS[42]["options"][QUESTIONS[42]["answer"]]
    assert 3 * (2 * 3 * 10) == 180 and 3 * (10**2) == 300 and "180 m e 300 m²" == QUESTIONS[43]["options"][QUESTIONS[43]["answer"]]
    assert round(6 * (4**2 * 1.7 / 4), 2) == 40.8 and "40,8 m²" == QUESTIONS[44]["options"][QUESTIONS[44]["answer"]]

    assert (3 * (10**2) * 30) / 1000 == 9.0 and "9,0 L" == QUESTIONS[45]["options"][QUESTIONS[45]["answer"]]
    assert (3 * (4**2) * 10) / 3 == 160 and "160 cm³" == QUESTIONS[46]["options"][QUESTIONS[46]["answer"]]
    assert (4 / 3) * 3 * (6**3) == 864 and "864 dm³" == QUESTIONS[47]["options"][QUESTIONS[47]["answer"]]
    assert 30 / (2 * 3) == 5 and "5 cm" == QUESTIONS[48]["options"][QUESTIONS[48]["answer"]]
    assert "3, 2 e 1" == QUESTIONS[49]["options"][QUESTIONS[49]["answer"]]

    assert 8 * 0.5 == 4.0 and "4,0 m" == QUESTIONS[50]["options"][QUESTIONS[50]["answer"]]
    assert round(10 * 1.73, 2) == 17.3 and "17,3 m" == QUESTIONS[51]["options"][QUESTIONS[51]["answer"]]
    assert (20 - 16 * (-1)) == 36 and int(round((2 * math.pi) / (math.pi / 5))) == 10 and "36 m e 10 min" == QUESTIONS[52]["options"][QUESTIONS[52]["answer"]]
    assert math.hypot(8 - 2, 9 - 1) == 10 and "10,0 km" == QUESTIONS[53]["options"][QUESTIONS[53]["answer"]]
    assert math.isqrt(36) == 6 and "(4, −3) e R = 6 m" in QUESTIONS[54]["options"][QUESTIONS[54]["answer"]]

    assert 6 * 5 * 4 == 120 and "120 senhas" == QUESTIONS[55]["options"][QUESTIONS[55]["answer"]]
    assert math.comb(7, 3) == 35 and "35" == QUESTIONS[56]["options"][QUESTIONS[56]["answer"]]
    assert Fraction(6, 18) == Fraction(1, 3) and "3" in QUESTIONS[57]["options"][QUESTIONS[57]["answer"]]
    assert Fraction(4, 10) * Fraction(3, 9) == Fraction(2, 15) and "15" in QUESTIONS[58]["options"][QUESTIONS[58]["answer"]]
    assert (1 - Fraction(1, 2) * Fraction(1, 2)) == Fraction(3, 4) and "75%" == QUESTIONS[59]["options"][QUESTIONS[59]["answer"]]

    return counts, ans_dist


def build_html():
    modules_json = json.dumps(MODULES, ensure_ascii=False)
    questions_json = json.dumps(QUESTIONS, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
<title>Prática Rápida — Matemática para o ENEM (60 Questões)</title>
<style>
  :root {{
    --bg: #F1F5F9;
    --surface: #FFFFFF;
    --surface-2: #F8FAFC;
    --text: #0F172A;
    --muted: #475569;
    --border: #CBD5E1;
    --primary: #0F3460;
    --primary-light: #EFF6FF;
    --accent: #047857;
    --accent-light: #ECFDF5;
    --warn: #B45309;
    --warn-light: #FFFBEB;
    --danger: #B91C1C;
    --danger-light: #FEF2F2;
    --purple: #6D28D9;
    --purple-light: #F5F3FF;
    --shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
    --radius: 14px;
  }}
  [data-theme="dark"] {{
    --bg: #0B1120;
    --surface: #1E293B;
    --surface-2: #0F172A;
    --text: #F1F5F9;
    --muted: #94A3B8;
    --border: #334155;
    --primary: #3B82F6;
    --primary-light: #172554;
    --accent: #10B981;
    --accent-light: #064E3B;
    --warn: #F59E0B;
    --warn-light: #451A03;
    --danger: #F87171;
    --danger-light: #450A0A;
    --purple: #A78BFA;
    --purple-light: #2E1065;
    --shadow: 0 4px 18px rgba(0, 0, 0, 0.35);
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    line-height: 1.55;
    -webkit-tap-highlight-color: transparent;
  }}
  code {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    background: rgba(148, 163, 184, 0.18);
    padding: 1px 5px;
    border-radius: 5px;
    font-size: 0.94em;
  }}
  .frac {{
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: middle;
    margin: 0 2px;
    line-height: 1.05;
    font-weight: 700;
  }}
  .frac .num {{
    border-bottom: 1.8px solid currentColor;
    padding: 0 4px 1px;
    font-size: 0.88em;
  }}
  .frac .den {{
    padding: 1px 4px 0;
    font-size: 0.88em;
  }}

  .app {{
    max-width: 920px;
    margin: 0 auto;
    padding: 16px 14px 44px;
  }}
  .topbar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 16px;
    background: var(--surface);
    padding: 12px 16px;
    border-radius: var(--radius);
    border: 1px solid var(--border);
    box-shadow: var(--shadow);
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 10px;
  }}
  .brand-badge {{
    background: linear-gradient(135deg, #0F3460, #1D4ED8);
    color: #FFFFFF;
    font-weight: 800;
    padding: 6px 11px;
    border-radius: 10px;
    font-size: 0.9rem;
    letter-spacing: 0.4px;
  }}
  .brand h1 {{
    margin: 0;
    font-size: 1.08rem;
  }}
  .brand p {{
    margin: 0;
    font-size: 0.8rem;
    color: var(--muted);
  }}
  .top-actions {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }}
  .btn {{
    appearance: none;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    padding: 9px 14px;
    min-height: 42px;
    border-radius: 10px;
    font-weight: 600;
    font-size: 0.9rem;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    transition: transform 0.08s ease, background 0.15s ease, border-color 0.15s ease;
  }}
  .btn:active {{ transform: scale(0.97); }}
  .btn-primary {{
    background: #0F3460;
    color: #FFFFFF;
    border-color: #0F3460;
  }}
  [data-theme="dark"] .btn-primary {{
    background: #2563EB;
    border-color: #2563EB;
  }}
  .btn-emerald {{
    background: #047857;
    color: #FFFFFF;
    border-color: #047857;
  }}
  .btn-amber {{
    background: var(--warn-light);
    color: var(--warn);
    border-color: var(--warn);
  }}
  .btn-purple {{
    background: var(--purple-light);
    color: var(--purple);
    border-color: var(--purple);
  }}
  .btn-danger {{
    background: var(--danger-light);
    color: var(--danger);
    border-color: var(--danger);
  }}
  .btn:disabled {{
    opacity: 0.45;
    cursor: not-allowed;
  }}

  /* Dashboard Stats & Quick Modes */
  .stats-row {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
    margin-bottom: 14px;
  }}
  .stat-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 12px 14px;
    box-shadow: var(--shadow);
  }}
  .stat-label {{
    font-size: 0.78rem;
    color: var(--muted);
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.4px;
  }}
  .stat-value {{
    font-size: 1.45rem;
    font-weight: 800;
    margin-top: 2px;
  }}

  .quick-modes {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 14px;
    margin-bottom: 18px;
    box-shadow: var(--shadow);
  }}
  .quick-modes h2 {{
    margin: 0 0 10px;
    font-size: 1rem;
  }}
  .quick-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
    gap: 10px;
  }}

  .modules-title {{
    margin: 6px 2px 10px;
    font-size: 1.05rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
  }}
  .modules-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(265px, 1fr));
    gap: 12px;
  }}
  .mod-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 14px;
    box-shadow: var(--shadow);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 10px;
    cursor: pointer;
    transition: transform 0.12s ease, border-color 0.15s ease;
  }}
  .mod-card:hover {{
    transform: translateY(-2px);
    border-color: var(--primary);
  }}
  .mod-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }}
  .mod-pill {{
    color: #FFFFFF;
    font-weight: 800;
    font-size: 0.78rem;
    padding: 3px 9px;
    border-radius: 7px;
  }}
  .mod-pdf {{
    font-size: 0.75rem;
    color: var(--muted);
    font-weight: 600;
  }}
  .mod-name {{
    font-weight: 700;
    font-size: 1rem;
    margin: 4px 0 2px;
  }}
  .mod-sub {{
    font-size: 0.82rem;
    color: var(--muted);
  }}
  .pbar-wrap {{
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 999px;
    height: 9px;
    overflow: hidden;
  }}
  .pbar-fill {{
    height: 100%;
    background: #10B981;
    transition: width 0.25s ease;
  }}
  .mod-foot {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.8rem;
    color: var(--muted);
    font-weight: 600;
  }}

  /* Quiz Runner View */
  .quiz-header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 12px;
  }}
  .dots-bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 14px;
    background: var(--surface);
    padding: 10px;
    border-radius: 12px;
    border: 1px solid var(--border);
  }}
  .q-dot {{
    min-width: 32px;
    height: 32px;
    padding: 0 6px;
    border-radius: 8px;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    font-weight: 700;
    font-size: 0.8rem;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }}
  .q-dot.active {{
    border: 2.5px solid var(--primary);
    box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.22);
  }}
  .q-dot.right {{
    background: #059669;
    color: #FFFFFF;
    border-color: #059669;
  }}
  .q-dot.wrong {{
    background: #DC2626;
    color: #FFFFFF;
    border-color: #DC2626;
  }}
  .q-dot.flagged {{
    outline: 2px dashed #D97706;
    outline-offset: 1px;
  }}

  .q-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 18px;
    box-shadow: var(--shadow);
  }}
  .q-meta {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    margin-bottom: 12px;
  }}
  .tag {{
    font-size: 0.78rem;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 7px;
    background: var(--primary-light);
    color: var(--primary);
  }}
  .timer-pill {{
    margin-left: auto;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 3px 10px;
    border-radius: 8px;
    background: var(--surface-2);
    border: 1px solid var(--border);
  }}
  .q-stem {{
    font-size: 1.08rem;
    line-height: 1.62;
    margin-bottom: 14px;
  }}
  .svg-box {{
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px;
    margin: 0 auto 14px;
    max-width: 440px;
    text-align: center;
  }}
  .q-svg {{
    width: 100%;
    height: auto;
    display: block;
    margin: 0 auto;
  }}

  .helpers-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
  }}
  .drawer {{
    border-radius: 11px;
    padding: 12px 14px;
    margin-bottom: 12px;
    font-size: 0.93rem;
    border: 1.5px solid;
  }}
  .drawer-cola {{
    background: var(--warn-light);
    border-color: var(--warn);
  }}
  .drawer-hint {{
    background: var(--purple-light);
    border-color: var(--purple);
  }}
  .drawer-pad {{
    background: #FFFFFF;
    border: 1.5px solid var(--border);
    border-radius: 12px;
    padding: 10px;
    margin-bottom: 14px;
  }}
  .pad-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8px;
    color: #0F172A;
    font-size: 0.85rem;
    font-weight: 700;
  }}
  #scratchCanvas {{
    width: 100%;
    height: 185px;
    border: 1px dashed #94A3B8;
    border-radius: 8px;
    background: #FAFAFA;
    touch-action: none;
    cursor: crosshair;
    display: block;
  }}

  .options-list {{
    display: flex;
    flex-direction: column;
    gap: 9px;
  }}
  .opt-btn {{
    display: flex;
    align-items: center;
    gap: 12px;
    width: 100%;
    text-align: left;
    padding: 12px 14px;
    min-height: 52px;
    border-radius: 12px;
    border: 1.5px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    font-size: 0.99rem;
    font-weight: 500;
    cursor: pointer;
    transition: border-color 0.12s ease, background 0.12s ease, opacity 0.2s ease;
  }}
  .opt-btn:hover:not(:disabled) {{
    border-color: var(--primary);
    background: var(--primary-light);
  }}
  .opt-letter {{
    width: 30px;
    height: 30px;
    flex-shrink: 0;
    border-radius: 8px;
    background: var(--surface);
    border: 1px solid var(--border);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.9rem;
  }}
  .opt-btn.eliminated {{
    opacity: 0.32;
    text-decoration: line-through;
  }}
  .opt-btn.correct {{
    border-color: #059669;
    background: var(--accent-light);
  }}
  .opt-btn.correct .opt-letter {{
    background: #059669;
    color: #FFFFFF;
    border-color: #059669;
  }}
  .opt-btn.wrong {{
    border-color: #DC2626;
    background: var(--danger-light);
  }}
  .opt-btn.wrong .opt-letter {{
    background: #DC2626;
    color: #FFFFFF;
    border-color: #DC2626;
  }}

  .feedback-box {{
    margin-top: 16px;
    border-radius: 12px;
    padding: 14px 16px;
    border: 1.5px solid;
  }}
  .feedback-box.ok {{
    background: var(--accent-light);
    border-color: #059669;
  }}
  .feedback-box.err {{
    background: var(--danger-light);
    border-color: #DC2626;
  }}
  .feedback-head {{
    font-weight: 800;
    font-size: 1.02rem;
    margin-bottom: 8px;
  }}
  .feedback-why {{
    font-size: 0.95rem;
    line-height: 1.62;
  }}

  .quiz-footer {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-top: 16px;
  }}

  .summary-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px;
    box-shadow: var(--shadow);
  }}
  .summary-list {{
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-top: 14px;
  }}
  .summary-item {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    border-radius: 10px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    font-size: 0.9rem;
  }}
  .hidden {{ display: none !important; }}
  @media (max-width: 560px) {{
    .q-stem {{ font-size: 1rem; }}
    .q-card {{ padding: 14px; }}
  }}
</style>
</head>
<body>
<div class="app">
  <header class="topbar">
    <div class="brand">
      <div class="brand-badge">ENEM</div>
      <div>
        <h1>Prática Rápida — Matemática do Zero</h1>
        <p>60 questões rápidas • 100% sincronizadas com os 12 Módulos do Resumão PDF</p>
      </div>
    </div>
    <div class="top-actions">
      <button id="btnChrono" class="btn" type="button" title="Ativar/Desativar cronômetro">⏱️ Cronômetro: ON</button>
      <button id="btnTheme" class="btn" type="button" title="Alternar tema Claro/Escuro">🌙 Escuro</button>
    </div>
  </header>

  <!-- DASHBOARD -->
  <section id="viewHome">
    <div class="stats-row">
      <div class="stat-card">
        <div class="stat-label">Progresso Geral</div>
        <div class="stat-value" id="statDone">0 / 60</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Acertos</div>
        <div class="stat-value" id="statAcc">—</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Para Revisar</div>
        <div class="stat-value" id="statErrors">0</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Tempo Médio</div>
        <div class="stat-value" id="statAvgTime">—</div>
      </div>
    </div>

    <div class="quick-modes">
      <h2>⚡ Modos de Treino Rápido</h2>
      <div class="quick-grid">
        <button class="btn btn-primary" type="button" onclick="startMixed(10)">⚡ Treino Relâmpago (10)</button>
        <button class="btn btn-emerald" type="button" onclick="startMixed(15)">🎯 Mini Simulado ENEM (15)</button>
        <button class="btn btn-amber" id="btnReviewErrors" type="button" onclick="startErrors()">🔁 Revisar Erros (0)</button>
        <button class="btn" type="button" onclick="startAll()">📚 Todas as 60 em Ordem</button>
      </div>
    </div>

    <div class="modules-title">
      <strong>📖 Praticar por Módulo do Resumão PDF (5 questões por módulo)</strong>
      <button class="btn btn-danger" type="button" onclick="resetProgress()" style="min-height:34px;padding:5px 10px;font-size:0.8rem;">🗑️ Zerar Progresso</button>
    </div>
    <div id="modulesGrid" class="modules-grid"></div>
  </section>

  <!-- QUIZ RUNNER -->
  <section id="viewQuiz" class="hidden">
    <div class="quiz-header">
      <button class="btn" type="button" onclick="goHome()">← Painel de Módulos</button>
      <div id="sessionLabel" style="font-weight:700;"></div>
      <button class="btn" type="button" id="btnFlag" onclick="toggleFlag()">🚩 Marcar</button>
    </div>

    <div id="dotsBar" class="dots-bar"></div>

    <div class="q-card">
      <div class="q-meta">
        <span id="qModBadge" class="mod-pill">M01</span>
        <span id="qTopicBadge" class="tag"></span>
        <span id="qIdBadge" class="tag"></span>
        <span id="qTargetBadge" class="tag"></span>
        <span id="qTimerBadge" class="timer-pill">⏱ 00s</span>
      </div>

      <div id="qStem" class="q-stem"></div>
      <div id="qSvgBox" class="svg-box hidden"></div>

      <div class="helpers-row">
        <button class="btn btn-amber" type="button" onclick="toggleCola()">📖 Cola do Resumão</button>
        <button class="btn btn-purple" type="button" id="btnHint" onclick="useHint()">💡 Dica (Elimina 2 erradas)</button>
        <button class="btn" type="button" onclick="togglePad()">✏️ Rascunho Livre</button>
      </div>

      <div id="drawerCola" class="drawer drawer-cola hidden"></div>
      <div id="drawerHint" class="drawer drawer-hint hidden"></div>
      <div id="drawerPad" class="drawer-pad hidden">
        <div class="pad-bar">
          <span>✏️ Rascunho para contas (use dedo, caneta ou mouse)</span>
          <button class="btn" type="button" onclick="clearPad()" style="min-height:30px;padding:3px 10px;font-size:0.8rem;">Limpar</button>
        </div>
        <canvas id="scratchCanvas"></canvas>
      </div>

      <div id="optionsList" class="options-list"></div>

      <div id="feedbackBox" class="feedback-box hidden">
        <div id="feedbackHead" class="feedback-head"></div>
        <div id="feedbackWhy" class="feedback-why"></div>
      </div>

      <div class="quiz-footer">
        <button class="btn" id="btnPrev" type="button" onclick="prevQ()">← Anterior</button>
        <div style="font-size:0.82rem;color:var(--muted);">Atalhos: teclas A–E ou 1–5 respondem • setas navegam</div>
        <button class="btn btn-primary" id="btnNext" type="button" onclick="nextQ()">Próxima →</button>
      </div>
    </div>
  </section>

  <!-- SESSION SUMMARY -->
  <section id="viewSummary" class="hidden">
    <div class="summary-card">
      <h2 style="margin-top:0;">🎉 Bloco Concluído!</h2>
      <div id="summaryHeadline" style="font-size:1.15rem;font-weight:700;margin-bottom:12px;"></div>
      <div style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:16px;">
        <button class="btn btn-primary" type="button" onclick="goHome()">← Voltar aos Módulos</button>
        <button class="btn btn-amber" id="btnRetryMissed" type="button" onclick="retrySessionMissed()">🔁 Refazer Só as Erradas Deste Bloco</button>
        <button class="btn btn-emerald" type="button" onclick="startMixed(10)">⚡ Novo Treino Relâmpago (10)</button>
      </div>
      <div id="summaryList" class="summary-list"></div>
    </div>
  </section>
</div>

<script>
const MODULES = {modules_json};
const QUESTIONS = {questions_json};
const LETTERS = ["A", "B", "C", "D", "E"];
const STORAGE_KEY = "enem_mat_rapida_v1";

// Armazenamento seguro com fallback em memória caso file:// bloqueie localStorage
let memoryStore = null;
function loadState() {{
  const fresh = {{ answers: {{}}, flagged: [], theme: "light", chrono: true }};
  try {{
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return memoryStore || fresh;
    const parsed = JSON.parse(raw);
    return {{ ...fresh, ...parsed, answers: parsed.answers || {{}}, flagged: parsed.flagged || [] }};
  }} catch (e) {{
    return memoryStore || fresh;
  }}
}}
function saveState() {{
  memoryStore = state;
  try {{
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  }} catch (e) {{
    // Fallback em memória já atualizado
  }}
}}

let state = loadState();
let session = {{
  title: "",
  qIndices: [],
  pos: 0,
  showCola: false,
  showHint: false,
  showPad: false,
}};
let qStartTime = Date.now();
let timerInterval = null;

function applyTheme() {{
  document.documentElement.setAttribute("data-theme", state.theme === "dark" ? "dark" : "light");
  document.getElementById("btnTheme").textContent = state.theme === "dark" ? "☀️ Claro" : "🌙 Escuro";
}}
function applyChronoBtn() {{
  document.getElementById("btnChrono").textContent = state.chrono ? "⏱️ Cronômetro: ON" : "⏱️ Cronômetro: OFF";
  const pill = document.getElementById("qTimerBadge");
  if (pill) pill.style.display = state.chrono ? "inline-flex" : "none";
}}

document.getElementById("btnTheme").addEventListener("click", () => {{
  state.theme = state.theme === "dark" ? "light" : "dark";
  saveState();
  applyTheme();
}});
document.getElementById("btnChrono").addEventListener("click", () => {{
  state.chrono = !state.chrono;
  saveState();
  applyChronoBtn();
}});

function getQById(id) {{
  return QUESTIONS.find(q => q.id === id);
}}
function getMod(modId) {{
  return MODULES.find(m => m.id === modId);
}}

function renderHome() {{
  stopTimer();
  document.getElementById("viewHome").classList.remove("hidden");
  document.getElementById("viewQuiz").classList.add("hidden");
  document.getElementById("viewSummary").classList.add("hidden");

  const ansEntries = Object.values(state.answers);
  const doneCount = ansEntries.length;
  const correctCount = ansEntries.filter(a => a.correct).length;
  const wrongIds = QUESTIONS.filter(q => state.answers[q.id] && !state.answers[q.id].correct).map(q => q.id);
  const timed = ansEntries.filter(a => typeof a.timeSec === "number" && a.timeSec > 0);
  const avgSec = timed.length ? Math.round(timed.reduce((s, a) => s + a.timeSec, 0) / timed.length) : 0;

  document.getElementById("statDone").textContent = `${{doneCount}} / ${{QUESTIONS.length}}`;
  document.getElementById("statAcc").textContent = doneCount ? `${{Math.round(100 * correctCount / doneCount)}}%` : "—";
  document.getElementById("statErrors").textContent = String(wrongIds.length + state.flagged.length);
  document.getElementById("statAvgTime").textContent = timed.length ? `${{avgSec}}s` : "—";

  const reviewIds = Array.from(new Set([...wrongIds, ...state.flagged]));
  const btnRev = document.getElementById("btnReviewErrors");
  btnRev.textContent = `🔁 Revisar Erros / Marcadas (${{reviewIds.length}})`;
  btnRev.disabled = reviewIds.length === 0;

  const grid = document.getElementById("modulesGrid");
  grid.innerHTML = "";
  MODULES.forEach(m => {{
    const qs = QUESTIONS.filter(q => q.mod === m.id);
    const mDone = qs.filter(q => state.answers[q.id]).length;
    const mOk = qs.filter(q => state.answers[q.id] && state.answers[q.id].correct).length;
    const pct = Math.round(100 * mOk / qs.length);

    const card = document.createElement("div");
    card.className = "mod-card";
    card.onclick = () => startModule(m.id);
    card.innerHTML = `
      <div>
        <div class="mod-top">
          <span class="mod-pill" style="background:${{m.color}}">${{m.id}}</span>
          <span class="mod-pdf">PDF ${{m.pdf}}</span>
        </div>
        <div class="mod-name">${{m.name}}</div>
        <div class="mod-sub">${{m.sub}}</div>
      </div>
      <div>
        <div class="pbar-wrap"><div class="pbar-fill" style="width:${{pct}}%"></div></div>
        <div class="mod-foot" style="margin-top:6px;">
          <span>${{mOk}}/5 acertos (${{mDone}}/5 feitas)</span>
          <span style="color:var(--primary)">Praticar →</span>
        </div>
      </div>
    `;
    grid.appendChild(card);
  }});
}}

function startSession(title, indices) {{
  if (!indices.length) return;
  session = {{ title, qIndices: indices, pos: 0, showCola: false, showHint: false, showPad: false }};
  document.getElementById("viewHome").classList.add("hidden");
  document.getElementById("viewSummary").classList.add("hidden");
  document.getElementById("viewQuiz").classList.remove("hidden");
  renderQuestion();
}}

function startModule(modId) {{
  const m = getMod(modId);
  const idxs = [];
  QUESTIONS.forEach((q, i) => {{ if (q.mod === modId) idxs.push(i); }});
  startSession(`${{m.id}} — ${{m.name}}`, idxs);
}}

function startAll() {{
  startSession("Todas as 60 Questões (M01 → M12)", QUESTIONS.map((_, i) => i));
}}

function shuffleArray(arr) {{
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {{
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }}
  return a;
}}

function startMixed(n) {{
  // Prioriza balancear módulos distintos no Mini Simulado
  const byMod = {{}};
  QUESTIONS.forEach((q, i) => {{
    if (!byMod[q.mod]) byMod[q.mod] = [];
    byMod[q.mod].push(i);
  }});
  const picked = [];
  const modList = shuffleArray(MODULES.map(m => m.id));
  for (const mid of modList) {{
    if (picked.length >= n) break;
    const pool = shuffleArray(byMod[mid]);
    picked.push(pool[0]);
  }}
  if (picked.length < n) {{
    const rest = shuffleArray(QUESTIONS.map((_, i) => i).filter(i => !picked.includes(i)));
    while (picked.length < n && rest.length) picked.push(rest.shift());
  }}
  startSession(n === 15 ? "🎯 Mini Simulado Relâmpago (15)" : "⚡ Treino Relâmpago (10)", picked);
}}

function startErrors() {{
  const idxs = [];
  QUESTIONS.forEach((q, i) => {{
    const ans = state.answers[q.id];
    if ((ans && !ans.correct) || state.flagged.includes(q.id)) idxs.push(i);
  }});
  if (!idxs.length) return;
  startSession("🔁 Revisão de Erros e Marcadas", idxs);
}}

function goHome() {{
  renderHome();
}}

function stopTimer() {{
  if (timerInterval) {{
    clearInterval(timerInterval);
    timerInterval = null;
  }}
}}

function startQuestionTimer(q) {{
  stopTimer();
  const pill = document.getElementById("qTimerBadge");
  const prevAns = state.answers[q.id];
  if (prevAns) {{
    pill.textContent = `⏱ ${{prevAns.timeSec || 0}}s`;
    return;
  }}
  qStartTime = Date.now();
  pill.textContent = "⏱ 0s";
  timerInterval = setInterval(() => {{
    if (!state.chrono) return;
    const sec = Math.floor((Date.now() - qStartTime) / 1000);
    pill.textContent = `⏱ ${{sec}}s`;
  }}, 500);
}}

function renderDots() {{
  const bar = document.getElementById("dotsBar");
  bar.innerHTML = "";
  session.qIndices.forEach((qIdx, sPos) => {{
    const q = QUESTIONS[qIdx];
    const ans = state.answers[q.id];
    const dot = document.createElement("button");
    dot.type = "button";
    dot.className = "q-dot";
    if (sPos === session.pos) dot.classList.add("active");
    if (ans) dot.classList.add(ans.correct ? "right" : "wrong");
    if (state.flagged.includes(q.id)) dot.classList.add("flagged");
    dot.textContent = String(sPos + 1);
    dot.title = `${{q.id}} (${{q.mod}})`;
    dot.onclick = () => {{
      session.pos = sPos;
      session.showCola = false;
      session.showHint = false;
      renderQuestion();
    }};
    bar.appendChild(dot);
  }});
}}

function renderQuestion() {{
  const qIdx = session.qIndices[session.pos];
  const q = QUESTIONS[qIdx];
  const mod = getMod(q.mod);
  const ans = state.answers[q.id];

  document.getElementById("sessionLabel").textContent =
    `${{session.title}} • Questão ${{session.pos + 1}} de ${{session.qIndices.length}}`;
  const isFlagged = state.flagged.includes(q.id);
  const btnFlag = document.getElementById("btnFlag");
  btnFlag.textContent = isFlagged ? "🚩 Marcada" : "🏳️ Marcar";
  btnFlag.className = isFlagged ? "btn btn-amber" : "btn";

  renderDots();

  const modBadge = document.getElementById("qModBadge");
  modBadge.textContent = `${{q.mod}} (${{mod.pdf}})`;
  modBadge.style.background = mod.color;
  document.getElementById("qTopicBadge").textContent = q.topic;
  document.getElementById("qIdBadge").textContent = q.id;
  document.getElementById("qTargetBadge").textContent = `Alvo: ~${{q.target_sec}}s`;
  applyChronoBtn();
  startQuestionTimer(q);

  document.getElementById("qStem").innerHTML = q.stem;
  const svgBox = document.getElementById("qSvgBox");
  if (q.svg) {{
    svgBox.innerHTML = q.svg;
    svgBox.classList.remove("hidden");
  }} else {{
    svgBox.innerHTML = "";
    svgBox.classList.add("hidden");
  }}

  const dCola = document.getElementById("drawerCola");
  dCola.innerHTML = `<b>📖 Cola do Resumão (${{q.mod}}):</b> ${{q.cola}}`;
  dCola.classList.toggle("hidden", !session.showCola);

  const usedHint = session.showHint || (ans && ans.usedHint);
  const dHint = document.getElementById("drawerHint");
  dHint.innerHTML = `<b>💡 Dica (2 erradas eliminadas abaixo):</b> ${{q.hint}}`;
  dHint.classList.toggle("hidden", !usedHint);
  document.getElementById("btnHint").disabled = Boolean(ans);

  document.getElementById("drawerPad").classList.toggle("hidden", !session.showPad);

  const list = document.getElementById("optionsList");
  list.innerHTML = "";
  q.options.forEach((optHtml, idx) => {{
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "opt-btn";
    if (!ans && usedHint && q.elim.includes(idx)) {{
      btn.classList.add("eliminated");
    }}
    if (ans) {{
      btn.disabled = true;
      if (idx === q.answer) btn.classList.add("correct");
      else if (idx === ans.selected) btn.classList.add("wrong");
    }}
    btn.innerHTML = `<span class="opt-letter">${{LETTERS[idx]}}</span><span>${{optHtml}}</span>`;
    btn.onclick = () => selectOption(idx);
    list.appendChild(btn);
  }});

  const fbBox = document.getElementById("feedbackBox");
  if (ans) {{
    fbBox.classList.remove("hidden", "ok", "err");
    fbBox.classList.add(ans.correct ? "ok" : "err");
    const head = document.getElementById("feedbackHead");
    if (ans.correct) {{
      head.textContent = `✅ Correto! (${{LETTERS[q.answer]}}) • Tempo: ${{ans.timeSec}}s${{ans.usedHint ? " (com dica)" : ""}}`;
    }} else {{
      head.textContent = `❌ Você marcou ${{LETTERS[ans.selected]}}, mas a correta é ${{LETTERS[q.answer]}}. Veja passo a passo:`;
    }}
    document.getElementById("feedbackWhy").innerHTML = q.why;
  }} else {{
    fbBox.classList.add("hidden");
  }}

  document.getElementById("btnPrev").disabled = session.pos === 0;
  const isLast = session.pos === session.qIndices.length - 1;
  document.getElementById("btnNext").textContent = isLast ? "Finalizar Bloco 🎉" : "Próxima →";
}}

function selectOption(idx) {{
  const q = QUESTIONS[session.qIndices[session.pos]];
  if (state.answers[q.id]) return;
  const elapsed = Math.max(1, Math.round((Date.now() - qStartTime) / 1000));
  stopTimer();
  state.answers[q.id] = {{
    selected: idx,
    correct: idx === q.answer,
    usedHint: session.showHint,
    timeSec: elapsed,
  }};
  saveState();
  renderQuestion();
}}

function toggleCola() {{
  session.showCola = !session.showCola;
  document.getElementById("drawerCola").classList.toggle("hidden", !session.showCola);
}}

function useHint() {{
  session.showHint = true;
  renderQuestion();
}}

function toggleFlag() {{
  const q = QUESTIONS[session.qIndices[session.pos]];
  const i = state.flagged.indexOf(q.id);
  if (i >= 0) state.flagged.splice(i, 1);
  else state.flagged.push(q.id);
  saveState();
  renderQuestion();
}}

function prevQ() {{
  if (session.pos > 0) {{
    session.pos--;
    session.showCola = false;
    session.showHint = false;
    clearPad();
    renderQuestion();
  }}
}}

function nextQ() {{
  if (session.pos < session.qIndices.length - 1) {{
    session.pos++;
    session.showCola = false;
    session.showHint = false;
    clearPad();
    renderQuestion();
  }} else {{
    showSummary();
  }}
}}

function showSummary() {{
  stopTimer();
  document.getElementById("viewQuiz").classList.add("hidden");
  document.getElementById("viewSummary").classList.remove("hidden");

  let ok = 0;
  let answered = 0;
  let missedIdxs = [];
  const list = document.getElementById("summaryList");
  list.innerHTML = "";

  session.qIndices.forEach((qIdx, sPos) => {{
    const q = QUESTIONS[qIdx];
    const ans = state.answers[q.id];
    const row = document.createElement("div");
    row.className = "summary-item";
    let statusTxt = "⬜ Não respondida";
    if (ans) {{
      answered++;
      if (ans.correct) {{
        ok++;
        statusTxt = `✅ ${{LETTERS[ans.selected]}} (${{ans.timeSec}}s)`;
      }} else {{
        missedIdxs.push(qIdx);
        statusTxt = `❌ Marcou ${{LETTERS[ans.selected]}} (Certa: ${{LETTERS[q.answer]}})`;
      }}
    }} else {{
      missedIdxs.push(qIdx);
    }}
    row.innerHTML = `<span><b>#${{sPos + 1}} [${{q.mod}} • ${{q.id}}]</b> ${{q.topic}}</span><span>${{statusTxt}}</span>`;
    list.appendChild(row);
  }});

  const pct = answered ? Math.round(100 * ok / session.qIndices.length) : 0;
  document.getElementById("summaryHeadline").textContent =
    `${{session.title}}: ${{ok}} de ${{session.qIndices.length}} acertos (${{pct}}%)`;
  const btnRetry = document.getElementById("btnRetryMissed");
  btnRetry.disabled = missedIdxs.length === 0;
  btnRetry.dataset.missed = JSON.stringify(missedIdxs);
}}

function retrySessionMissed() {{
  const idxs = JSON.parse(document.getElementById("btnRetryMissed").dataset.missed || "[]");
  if (!idxs.length) return;
  // Limpa apenas as respostas das erradas deste bloco para tentar de novo
  idxs.forEach(i => delete state.answers[QUESTIONS[i].id]);
  saveState();
  startSession("🔁 Refazendo Erradas / Puladas", idxs);
}}

function resetProgress() {{
  if (!confirm("Zerar todas as respostas e marcações salvas neste dispositivo?")) return;
  state.answers = {{}};
  state.flagged = [];
  saveState();
  renderHome();
}}

// Rascunho Livre (Canvas touch/mouse)
function resizeCanvas() {{
  const canvas = document.getElementById("scratchCanvas");
  const rect = canvas.getBoundingClientRect();
  const targetW = Math.round(rect.width);
  const targetH = Math.round(rect.height);
  if (targetW > 0 && canvas.dataset.sized !== `${{targetW}}x${{targetH}}`) {{
    canvas.width = targetW;
    canvas.height = targetH;
    canvas.dataset.sized = `${{targetW}}x${{targetH}}`;
  }}
}}
function togglePad() {{
  session.showPad = !session.showPad;
  document.getElementById("drawerPad").classList.toggle("hidden", !session.showPad);
  if (session.showPad) setTimeout(resizeCanvas, 20);
}}
function clearPad() {{
  const canvas = document.getElementById("scratchCanvas");
  const ctx = canvas.getContext("2d");
  ctx.clearRect(0, 0, canvas.width, canvas.height);
}}
(function setupPad() {{
  const canvas = document.getElementById("scratchCanvas");
  const ctx = canvas.getContext("2d");
  let drawing = false;
  function getPos(e) {{
    const r = canvas.getBoundingClientRect();
    return {{ x: e.clientX - r.left, y: e.clientY - r.top }};
  }}
  canvas.addEventListener("pointerdown", e => {{
    if (!canvas.dataset.sized) resizeCanvas();
    drawing = true;
    canvas.setPointerCapture(e.pointerId);
    const p = getPos(e);
    ctx.beginPath();
    ctx.moveTo(p.x, p.y);
    ctx.lineWidth = 2.4;
    ctx.lineCap = "round";
    ctx.strokeStyle = "#0F3460";
  }});
  canvas.addEventListener("pointermove", e => {{
    if (!drawing) return;
    const p = getPos(e);
    ctx.lineTo(p.x, p.y);
    ctx.stroke();
  }});
  canvas.addEventListener("pointerup", () => {{ drawing = false; }});
  canvas.addEventListener("pointercancel", () => {{ drawing = false; }});
}})();

// Atalhos de teclado (PC / teclado Bluetooth)
document.addEventListener("keydown", e => {{
  if (document.getElementById("viewQuiz").classList.contains("hidden")) return;
  const k = e.key.toUpperCase();
  const map = {{ "A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "1": 0, "2": 1, "3": 2, "4": 3, "5": 4 }};
  if (k in map) selectOption(map[k]);
  else if (e.key === "ArrowRight") nextQ();
  else if (e.key === "ArrowLeft") prevQ();
}});

applyTheme();
applyChronoBtn();
renderHome();
</script>
</body>
</html>
"""


def main():
    counts, ans_dist = verify_questions()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    html_text = build_html()
    OUT_PATH.write_text(html_text, encoding="utf-8")
    print(f"OK! HTML gerado em: {OUT_PATH} ({OUT_PATH.stat().st_size} bytes)")
    print("Questões por módulo:", counts)
    print("Distribuição do gabarito (0=A..4=E):", ans_dist)


if __name__ == "__main__":
    main()
