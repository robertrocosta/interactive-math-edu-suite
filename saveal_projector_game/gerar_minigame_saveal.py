#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gera o Minigame Interativo para Projetor: "Desafio do Bombom - Missão SAVEAL"
(HTML5 100% standalone com imagens em Base64, SVGs didáticos, efeitos sonoros WebAudio,
chuva de bombons/confetes, sorteador de alunos e explicação passo a passo).
Contém:
- 20 Questões exclusivas para o 4º Ano (D26, D20, D22, D05, D07)
- 20 Questões exclusivas para o 5º Ano (EF05MA20, EF05MA07, EF05MA05, EF05MA08, EF05MA14)
"""

import base64
import json
import os

OUT_HTML = os.path.join(os.path.dirname(__file__), "output", "Minigame_Desafio_do_Bombom_SAVEAL.html")
os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)


def svg_placeholder_b64(label: str, bg: str) -> str:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 48"><rect width="120" height="48" rx="10" fill="{bg}"/><text x="60" y="30" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="bold" font-size="16">{label}</text></svg>'
    return base64.b64encode(svg.encode('utf-8')).decode('ascii')

belem_b64 = svg_placeholder_b64('EDU', '#1e3a8a')
nuti_b64 = svg_placeholder_b64('MATH', '#047857')

# Banco de 40 questões (20 do 4º Ano + 20 do 5º Ano) com SVGs ilustrativos e explicações detalhadas em HTML puro
QUESTIONS = [
    # ==================== 4º ANO (20 QUESTÕES) ====================
    # D26 - Porcentagem (4 questões)
    {
        "id": "4A-01",
        "ano": "4",
        "code": "D26",
        "topic": "Porcentagem (25%, 50%, 100%)",
        "q": "O Professor Robert dividiu uma barra de chocolate em 4 partes iguais e deu 1 parte para o aluno que acertou a primeira pergunta, como mostra o desenho abaixo. Qual porcentagem da barra esse aluno ganhou?",
        "svg": """<svg viewBox="0 0 420 95" width="100%" height="95">
            <rect x="30" y="18" width="90" height="52" rx="6" fill="#f59e0b" stroke="#92400e" stroke-width="3"/>
            <rect x="120" y="18" width="90" height="52" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="3"/>
            <rect x="210" y="18" width="90" height="52" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="3"/>
            <rect x="300" y="18" width="90" height="52" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="3"/>
            <text x="75" y="50" text-anchor="middle" fill="#fff" font-weight="900" font-size="20">1/4</text>
            <text x="210" y="88" text-anchor="middle" fill="#78350f" font-weight="bold" font-size="14">1 parte pintada de 4 partes iguais</text>
        </svg>""",
        "options": ["10%", "25%", "50%", "100%"],
        "correct": 1,
        "hint": "Lembre-se: a barra inteira é 100%. Metade é 50%, e a metade da metade (1 quarto) é...",
        "why": "A barra inteira vale <strong>100%</strong>. Dividindo em 4 partes iguais (<strong>100 ÷ 4 = 25</strong>), cada pedaço corresponde exatamente à quarta parte (1/4), ou seja, <strong>25%</strong>!"
    },
    {
        "id": "4A-02",
        "ano": "4",
        "code": "D26",
        "topic": "Porcentagem (25%, 50%, 100%)",
        "q": "Em uma loja de Belém, uma mochila escolar que custava R$ 80,00 está sendo vendida com 50% de desconto à vista. Qual é o valor do desconto em reais?",
        "svg": "",
        "options": ["R$ 20,00", "R$ 30,00", "R$ 40,00", "R$ 50,00"],
        "correct": 2,
        "hint": "50% significa exatamente a METADE do valor! Qual é a metade de 80?",
        "why": "<strong>50% é sempre a METADE (÷ 2)!</strong> Basta dividir o preço por 2: <strong>R$ 80,00 ÷ 2 = R$ 40,00</strong>. Cuidado para não confundir 50% com R$ 50,00!"
    },
    {
        "id": "4A-03",
        "ano": "4",
        "code": "D26",
        "topic": "Porcentagem (25%, 50%, 100%)",
        "q": "O pacote de bombons do Professor Robert tinha 40 bombons. Durante a primeira parte do Aulão, os alunos já ganharam 25% desses bombons. Quantos bombons já foram ganhos?",
        "svg": "",
        "options": ["10 bombons", "15 bombons", "20 bombons", "25 bombons"],
        "correct": 0,
        "hint": "Para achar 25%, basta achar a metade da metade (dividir por 4)!",
        "why": "<strong>25% é um quarto (÷ 4):</strong> a metade de 40 é 20, e a metade de 20 é <strong>10 bombons</strong> (40 ÷ 4 = 10)."
    },
    {
        "id": "4A-04",
        "ano": "4",
        "code": "D26",
        "topic": "Porcentagem (25%, 50%, 100%)",
        "q": "Na sala do 4º ano estudam 28 alunos. Hoje, 100% da turma trouxe o caderno de Matemática e 50% da turma veio com a camisa do projeto. Quantos alunos trouxeram o caderno e quantos vieram com a camisa?",
        "svg": "",
        "options": ["100 alunos e 50 alunos", "28 alunos e 14 alunos", "28 alunos e 7 alunos", "14 alunos e 7 alunos"],
        "correct": 1,
        "hint": "100% é a turma TODA! E 50% é a METADE da turma!",
        "why": "<strong>100% é o total inteiro</strong> (todos os <strong>28 alunos</strong>), e <strong>50% é a metade</strong> (28 ÷ 2 = <strong>14 alunos</strong>)."
    },

    # D20 - Problemas de Multiplicação e Divisão (4 questões)
    {
        "id": "4A-05",
        "ano": "4",
        "code": "D20",
        "topic": "Multiplicação e Divisão",
        "q": "No refeitório da escola há 7 mesas grandes, e em cada mesa sentam exatamente 12 alunos. Se todas as mesas estiverem cheias, quantos alunos estarão sentados ao todo?",
        "svg": "",
        "options": ["19 alunos", "74 alunos", "84 alunos", "96 alunos"],
        "correct": 2,
        "hint": "São 7 grupos iguais de 12 alunos. Multiplicamos 7 × 12!",
        "why": "Como cada uma das 7 mesas tem 12 lugares iguais, fazemos a multiplicação: <strong>7 × 12 = 84 alunos</strong> (pois 7 × 10 = 70 e 7 × 2 = 14 → 70 + 14 = 84)."
    },
    {
        "id": "4A-06",
        "ano": "4",
        "code": "D20",
        "topic": "Multiplicação e Divisão",
        "q": "Seu Antônio colheu 96 laranjas em seu sítio em Belém e quer colocá-las igualmente em 8 sacolas. Quantas laranjas ficarão em cada sacola?",
        "svg": "",
        "options": ["11 laranjas", "12 laranjas", "14 laranjas", "88 laranjas"],
        "correct": 1,
        "hint": "Repartir igualmente significa DIVIDIR: 96 dividido por 8!",
        "why": "Para distribuir 96 laranjas igualmente em 8 sacolas, dividimos: <strong>96 ÷ 8 = 12 laranjas</strong> em cada sacola (pois 8 × 12 = 96)."
    },
    {
        "id": "4A-07",
        "ano": "4",
        "code": "D20",
        "topic": "Multiplicação e Divisão",
        "q": "Para a festa da escola, Júlia pode escolher 1 sabor de picolé entre 5 opções (morango, uva, limão, coco ou chocolate) e 1 cobertura entre 3 opções. Quantas combinações diferentes ela pode fazer?",
        "svg": "",
        "options": ["8 combinações", "12 combinações", "15 combinações", "20 combinações"],
        "correct": 2,
        "hint": "Em problemas de combinação, multiplicamos o número de sabores pelo número de coberturas!",
        "why": "Para cada um dos 5 sabores de picolé existem 3 opções de cobertura. Multiplicando: <strong>5 × 3 = 15 combinações diferentes</strong>!"
    },
    {
        "id": "4A-08",
        "ano": "4",
        "code": "D20",
        "topic": "Multiplicação e Divisão",
        "q": "Lucas tem 18 bolinhas de gude. Seu irmão Pedro tem o DOBRO dessa quantidade e resolveu repartir todas as bolinhas dele igualmente entre 3 caixinhas. Quantas bolinhas ficaram em cada caixinha de Pedro?",
        "svg": "",
        "options": ["6 bolinhas", "12 bolinhas", "24 bolinhas", "36 bolinhas"],
        "correct": 1,
        "hint": "Primeiro calcule o dobro de 18 (18 × 2) e depois divida o resultado por 3!",
        "why": "1º passo: O dobro de 18 é <strong>18 × 2 = 36 bolinhas</strong>.<br>2º passo: Dividindo igualmente em 3 caixinhas: <strong>36 ÷ 3 = 12 bolinhas</strong>!"
    },

    # D22 - Números Racionais na Forma Decimal (4 questões)
    {
        "id": "4A-09",
        "ano": "4",
        "code": "D22",
        "topic": "Números Decimais",
        "q": "Observe a reta numérica abaixo dividida em décimos (10 partes iguais entre cada número inteiro). Qual número decimal está na posição da estrela vermelha?",
        "svg": """<svg viewBox="0 0 500 90" width="100%" height="90">
            <line x1="30" y1="50" x2="470" y2="50" stroke="#0f172a" stroke-width="3"/>
            <g stroke="#334155" stroke-width="2">
                <line x1="50" y1="32" x2="50" y2="68" stroke-width="3.5"/>
                <line x1="70" y1="40" x2="70" y2="60"/><line x1="90" y1="40" x2="90" y2="60"/><line x1="110" y1="40" x2="110" y2="60"/><line x1="130" y1="40" x2="130" y2="60"/>
                <line x1="150" y1="36" x2="150" y2="64" stroke-width="2.5"/>
                <line x1="170" y1="40" x2="170" y2="60"/><line x1="190" y1="40" x2="190" y2="60"/><line x1="210" y1="40" x2="210" y2="60"/><line x1="230" y1="40" x2="230" y2="60"/>
                <line x1="250" y1="32" x2="250" y2="68" stroke-width="3.5"/>
                <line x1="270" y1="40" x2="270" y2="60"/><line x1="290" y1="40" x2="290" y2="60"/><line x1="310" y1="40" x2="310" y2="60"/><line x1="330" y1="40" x2="330" y2="60"/>
                <line x1="350" y1="36" x2="350" y2="64" stroke-width="2.5"/>
                <line x1="370" y1="40" x2="370" y2="60"/><line x1="390" y1="40" x2="390" y2="60"/><line x1="410" y1="40" x2="410" y2="60"/><line x1="430" y1="40" x2="430" y2="60"/>
                <line x1="450" y1="32" x2="450" y2="68" stroke-width="3.5"/>
            </g>
            <text x="50" y="85" text-anchor="middle" font-weight="900" font-size="18" fill="#0f172a">0</text>
            <text x="250" y="85" text-anchor="middle" font-weight="900" font-size="18" fill="#0f172a">1</text>
            <text x="450" y="85" text-anchor="middle" font-weight="900" font-size="18" fill="#0f172a">2</text>
            <circle cx="330" cy="50" r="8" fill="#dc2626"/>
            <text x="330" y="25" text-anchor="middle" font-weight="900" font-size="20" fill="#dc2626">★ ?</text>
        </svg>""",
        "options": ["0,4", "1,3", "1,4", "1,8"],
        "correct": 2,
        "hint": "Conte quantos tracinhos a estrela andou depois do número 1!",
        "why": "Cada tracinho vale <strong>0,1</strong> (um décimo). Como a estrela está no <strong>4º tracinho depois do número 1</strong>, ela indica o número decimal <strong>1,4</strong>!"
    },
    {
        "id": "4A-10",
        "ano": "4",
        "code": "D22",
        "topic": "Números Decimais",
        "q": "Beatriz juntou as seguintes moedas para comprar um lanche: 2 moedas de R$ 1,00, 3 moedas de R$ 0,50 e 3 moedas de R$ 0,25. Quanto Beatriz tem ao todo?",
        "svg": "",
        "options": ["R$ 3,75", "R$ 4,00", "R$ 4,25", "R$ 4,50"],
        "correct": 2,
        "hint": "Some por partes: 2,00 + 1,50 (três de 50 centavos) + 0,75 (três de 25 centavos)!",
        "why": "Calculando parte por parte:<br>• 2 moedas de R$ 1,00 = <strong>R$ 2,00</strong><br>• 3 moedas de R$ 0,50 = <strong>R$ 1,50</strong><br>• 3 moedas de R$ 0,25 = <strong>R$ 0,75</strong><br>Somando tudo: <strong>2,00 + 1,50 + 0,75 = R$ 4,25</strong>!"
    },
    {
        "id": "4A-11",
        "ano": "4",
        "code": "D22",
        "topic": "Números Decimais",
        "q": "Quatro alunos mediram o comprimento de suas fitas métricas artesanais: Alice (0,65 m), Bruno (0,8 m), Carla (0,72 m) e Diego (0,59 m). Quem tem a fita MAIS COMPRIDA?",
        "svg": "",
        "options": ["Alice (0,65 m)", "Bruno (0,8 m)", "Carla (0,72 m)", "Diego (0,59 m)"],
        "correct": 1,
        "hint": "Coloque um zero no final do 0,8 para igualar as duas casas depois da vírgula!",
        "why": "<strong>Macete de Ouro:</strong> Igualando as casas com zero, 0,8 m vira <strong>0,80 m (80 centímetros)</strong>, que é maior que 0,72 m, 0,65 m e 0,59 m! Portanto, <strong>Bruno</strong> tem a maior medida."
    },
    {
        "id": "4A-12",
        "ano": "4",
        "code": "D22",
        "topic": "Números Decimais",
        "q": "Qual é a representação em número decimal da fração 7/10 (sete décimos)?",
        "svg": "",
        "options": ["0,07", "0,7", "7,0", "7,10"],
        "correct": 1,
        "hint": "Décimos têm apenas UMA casa depois da vírgula!",
        "why": "A fração <strong>7/10</strong> lê-se <strong>sete décimos</strong> e escreve-se com 1 casa após a vírgula: <strong>0,7</strong> (lembre-se: 0,07 seriam sete centésimos)."
    },

    # D05 - Área e Perímetro em Malha Quadriculada (4 questões)
    {
        "id": "4A-13",
        "ano": "4",
        "code": "D05",
        "topic": "Área e Perímetro na Malha",
        "q": "Observe o canteiro azul desenhado na malha quadriculada, onde cada quadradinho tem lado de 1 metro. Qual é o PERÍMETRO (contorno) desse canteiro?",
        "svg": """<svg viewBox="0 0 320 150" width="100%" height="145">
            <g stroke="#cbd5e1" stroke-width="1">
                <line x1="40" y1="15" x2="280" y2="15"/><line x1="40" y1="45" x2="280" y2="45"/><line x1="40" y1="75" x2="280" y2="75"/><line x1="40" y1="105" x2="280" y2="105"/><line x1="40" y1="135" x2="280" y2="135"/>
                <line x1="40" y1="15" x2="40" y2="135"/><line x1="70" y1="15" x2="70" y2="135"/><line x1="100" y1="15" x2="100" y2="135"/><line x1="130" y1="15" x2="130" y2="135"/><line x1="160" y1="15" x2="160" y2="135"/><line x1="190" y1="15" x2="190" y2="135"/><line x1="220" y1="15" x2="220" y2="135"/><line x1="250" y1="15" x2="250" y2="135"/><line x1="280" y1="15" x2="280" y2="135"/>
            </g>
            <rect x="70" y="45" width="120" height="60" fill="#93c5fd" stroke="#dc2626" stroke-width="4"/>
            <line x1="100" y1="45" x2="100" y2="105" stroke="#1e40af" stroke-width="1.5"/>
            <line x1="130" y1="45" x2="130" y2="105" stroke="#1e40af" stroke-width="1.5"/>
            <line x1="160" y1="45" x2="160" y2="105" stroke="#1e40af" stroke-width="1.5"/>
            <line x1="70" y1="75" x2="190" y2="75" stroke="#1e40af" stroke-width="1.5"/>
            <text x="245" y="75" text-anchor="middle" fill="#0f172a" font-weight="bold" font-size="13">Lado = 1 m</text>
        </svg>""",
        "options": ["6 metros", "8 metros", "12 metros", "14 metros"],
        "correct": 2,
        "hint": "Perímetro é a CERCA (contorno vermelho por fora)! Some os 4 lados do retângulo!",
        "why": "Contando os tracinhos da borda vermelha: são <strong>4 em cima + 2 na direita + 4 embaixo + 2 na esquerda = 12 metros</strong>! (Cuidado: 8 seria a área por dentro)."
    },
    {
        "id": "4A-14",
        "ano": "4",
        "code": "D05",
        "topic": "Área e Perímetro na Malha",
        "q": "Na malha quadriculada abaixo, cada quadradinho representa 1 m² de piso. Qual é a ÁREA total da figura verde em formato de 'T'?",
        "svg": """<svg viewBox="0 0 320 150" width="100%" height="145">
            <g fill="#86efac" stroke="#15803d" stroke-width="2.5">
                <rect x="70" y="20" width="30" height="30"/><rect x="100" y="20" width="30" height="30"/><rect x="130" y="20" width="30" height="30"/><rect x="160" y="20" width="30" height="30"/><rect x="190" y="20" width="30" height="30"/>
                <rect x="130" y="50" width="30" height="30"/><rect x="130" y="80" width="30" height="30"/><rect x="130" y="110" width="30" height="30"/>
            </g>
        </svg>""",
        "options": ["7 m²", "8 m²", "15 m²", "18 m²"],
        "correct": 1,
        "hint": "ÁREA é a quantidade de quadradinhos por dentro da figura! Conte todos os quadradinhos verdes!",
        "why": "Basta contar os quadradinhos verdes: são <strong>5 na fileira de cima + 3 na coluna do meio = 8 quadradinhos</strong>, logo a área é <strong>8 m²</strong>!"
    },
    {
        "id": "4A-15",
        "ano": "4",
        "code": "D05",
        "topic": "Área e Perímetro na Malha",
        "q": "Uma praça quadrada tem 10 metros de medida em cada lado. Se um atleta der 1 volta completa correndo exatamente pela borda dessa praça, quantos metros ele correrá?",
        "svg": "",
        "options": ["20 metros", "30 metros", "40 metros", "100 metros"],
        "correct": 2,
        "hint": "Um quadrado tem 4 lados iguais! 1 volta na borda é o perímetro!",
        "why": "Dar uma volta na borda é percorrer o <strong>perímetro</strong> dos 4 lados do quadrado: <strong>10 + 10 + 10 + 10 = 40 metros</strong>!"
    },
    {
        "id": "4A-16",
        "ano": "4",
        "code": "D05",
        "topic": "Área e Perímetro na Malha",
        "q": "Observe o telhado laranja na malha quadriculada. Ele é formado por 4 quadradinhos inteiros no meio e 2 triângulos (metades de quadradinho) nas pontas. Qual é a ÁREA total desse telhado?",
        "svg": """<svg viewBox="0 0 320 120" width="100%" height="115">
            <g fill="#fdba74" stroke="#c2410c" stroke-width="2.5">
                <polygon points="50,85 90,35 90,85"/>
                <rect x="90" y="35" width="35" height="50"/>
                <rect x="125" y="35" width="35" height="50"/>
                <rect x="160" y="35" width="35" height="50"/>
                <rect x="195" y="35" width="35" height="50"/>
                <polygon points="230,35 270,85 230,85"/>
            </g>
            <text x="160" y="108" text-anchor="middle" fill="#9a3412" font-weight="bold" font-size="13">4 quadrados inteiros + 2 metades nas pontas</text>
        </svg>""",
        "options": ["4 quadradinhos", "5 quadradinhos", "6 quadradinhos", "8 quadradinhos"],
        "correct": 1,
        "hint": "Junte as 2 metades das pontas: elas formam mais 1 quadradinho inteiro!",
        "why": "Temos <strong>4 quadradinhos inteiros</strong> no centro, e as <strong>2 metades</strong> nas pontas juntam-se formando <strong>mais 1 quadradinho inteiro</strong>: <strong>4 + 1 = 5 quadradinhos</strong>!"
    },

    # D07 - Medidas Padronizadas (4 questões)
    {
        "id": "4A-17",
        "ano": "4",
        "code": "D07",
        "topic": "Medidas (km, m, cm, kg, g, L, mL)",
        "q": "Marcos comprou uma corda de 2 metros de comprimento para pular e cortou um pedaço de 40 centímetros que estava sobrando. Com quantos CENTÍMETROS a corda ficou?",
        "svg": "",
        "options": ["38 cm", "60 cm", "160 cm", "240 cm"],
        "correct": 2,
        "hint": "Lembre-se: 1 metro tem 100 cm! Então 2 metros têm quantos centímetros?",
        "why": "Primeiro transformamos metros em centímetros: <strong>2 m = 200 cm</strong>. Depois subtraímos os 40 cm cortados: <strong>200 − 40 = 160 cm</strong>!"
    },
    {
        "id": "4A-18",
        "ano": "4",
        "code": "D07",
        "topic": "Medidas (km, m, cm, kg, g, L, mL)",
        "q": "Uma garrafa térmica contém exatamente 1 litro (1 L) de chocolate quente. Quantas canecas de 200 mL podem ser enchidas completamente com o conteúdo dessa garrafa?",
        "svg": "",
        "options": ["2 canecas", "4 canecas", "5 canecas", "10 canecas"],
        "correct": 2,
        "hint": "1 Litro é igual a 1.000 mL! Quantas vezes 200 mL cabe dentro de 1.000 mL?",
        "why": "Como <strong>1 L = 1.000 mL</strong>, dividimos <strong>1.000 ÷ 200 = 5 canecas</strong> (pois 5 × 200 mL = 1.000 mL)."
    },
    {
        "id": "4A-19",
        "ano": "4",
        "code": "D07",
        "topic": "Medidas (km, m, cm, kg, g, L, mL)",
        "q": "Dona Rosa foi à feira de Belém comprar 1 quilograma (1 kg) de feijão verde. A balança mostrou que na sacola já havia 650 gramas. Quantos gramas faltam para completar 1 kg?",
        "svg": "",
        "options": ["250 g", "350 g", "450 g", "649 g"],
        "correct": 1,
        "hint": "1 kg tem 1.000 gramas! Faça 1.000 menos 650!",
        "why": "Sabemos que <strong>1 kg = 1.000 g</strong>. Fazendo a subtração: <strong>1.000 − 650 = 350 g</strong>!"
    },
    {
        "id": "4A-20",
        "ano": "4",
        "code": "D07",
        "topic": "Medidas (km, m, cm, kg, g, L, mL)",
        "q": "Uma estrada vicinal em Belém tem 3 quilômetros (3 km) de extensão. A prefeitura já pavimentou 1.800 metros dessa estrada. Quantos METROS faltam ser pavimentados?",
        "svg": "",
        "options": ["200 metros", "1.200 metros", "1.797 metros", "2.200 metros"],
        "correct": 1,
        "hint": "Cada 1 km vale 1.000 metros, então 3 km valem 3.000 metros!",
        "why": "Transformando 3 km em metros temos <strong>3.000 m</strong>. Subtraindo a parte já pronta: <strong>3.000 − 1.800 = 1.200 metros</strong>!"
    },

    # ==================== 5º ANO (20 QUESTÕES) ====================
    # EF05MA20 - Perímetro e Área de Figuras Planas (4 questões)
    {
        "id": "5A-01",
        "ano": "5",
        "code": "EF05MA20",
        "topic": "Perímetro e Área de Figuras Planas",
        "q": "A quadra esportiva da escola tem formato retangular, medindo 20 metros de comprimento e 10 metros de largura. Qual é o PERÍMETRO (contorno total) e qual é a ÁREA dessa quadra, respectivamente?",
        "svg": """<svg viewBox="0 0 360 115" width="100%" height="110">
            <rect x="80" y="20" width="200" height="70" fill="#ddd6fe" stroke="#6d28d9" stroke-width="3.5"/>
            <text x="180" y="15" text-anchor="middle" font-weight="bold" font-size="14" fill="#4c1d95">20 m</text>
            <text x="180" y="108" text-anchor="middle" font-weight="bold" font-size="14" fill="#4c1d95">20 m</text>
            <text x="55" y="60" text-anchor="middle" font-weight="bold" font-size="14" fill="#4c1d95">10 m</text>
            <text x="305" y="60" text-anchor="middle" font-weight="bold" font-size="14" fill="#4c1d95">10 m</text>
            <text x="180" y="60" text-anchor="middle" font-weight="bold" font-size="15" fill="#5b21b6">Quadra Retangular</text>
        </svg>""",
        "options": ["30 m e 200 m²", "60 m e 200 m²", "60 m e 40 m²", "200 m e 60 m²"],
        "correct": 1,
        "hint": "Perímetro soma TODOS os 4 lados (20+10+20+10). Área multiplica Comprimento × Largura (20×10)!",
        "why": "• <strong>Perímetro (soma dos 4 lados):</strong> 20 + 10 + 20 + 10 = <strong>60 m</strong><br>• <strong>Área (base × altura):</strong> 20 × 10 = <strong>200 m²</strong>!"
    },
    {
        "id": "5A-02",
        "ano": "5",
        "code": "EF05MA20",
        "topic": "Perímetro e Área de Figuras Planas",
        "q": "Na malha quadriculada, o lado de cada quadradinho vale 3 METROS. A região pintada tem um contorno formado por 10 lados de quadradinho. Qual é o perímetro real dessa região em metros?",
        "svg": "",
        "options": ["10 metros", "13 metros", "20 metros", "30 metros"],
        "correct": 3,
        "hint": "Se são 10 lados de quadradinho e cada lado mede 3 metros, basta multiplicar 10 por 3!",
        "why": "Muita atenção na escala da malha! Como o contorno tem 10 lados de quadradinho e cada lado mede 3 m, o perímetro real é <strong>10 × 3 = 30 metros</strong>!"
    },
    {
        "id": "5A-03",
        "ano": "5",
        "code": "EF05MA20",
        "topic": "Perímetro e Área de Figuras Planas",
        "q": "Seu José quer colocar rodapé de madeira em toda a volta de um quarto quadrado que mede 4 metros de lado, deixando apenas o vão da porta de 1 metro sem rodapé. Quantos metros de rodapé ele vai usar?",
        "svg": "",
        "options": ["12 metros", "15 metros", "16 metros", "17 metros"],
        "correct": 1,
        "hint": "Calcule o perímetro dos 4 lados do quadrado (4 × 4) e tire 1 metro da porta!",
        "why": "O contorno completo do quarto quadrado é <strong>4 × 4 = 16 metros</strong>. Descontando 1 metro da porta: <strong>16 − 1 = 15 metros</strong>!"
    },
    {
        "id": "5A-04",
        "ano": "5",
        "code": "EF05MA20",
        "topic": "Perímetro e Área de Figuras Planas",
        "q": "Uma sala retangular tem 6 metros de largura por 9 metros de comprimento. Quantos metros quadrados de cerâmica são necessários para revestir todo o piso dessa sala?",
        "svg": "",
        "options": ["15 m²", "30 m²", "45 m²", "54 m²"],
        "correct": 3,
        "hint": "Revestir o piso é calcular a ÁREA: multiplique 6 × 9!",
        "why": "A área de um retângulo é calculada multiplicando comprimento por largura: <strong>9 × 6 = 54 m²</strong>!"
    },

    # EF05MA07 - Divisão com Resto (4 questões)
    {
        "id": "5A-05",
        "ano": "5",
        "code": "EF05MA07",
        "topic": "Divisão com Resto",
        "q": "O Professor Robert levou 85 bombons para dividir igualmente entre 9 grupos de estudo. Cada grupo recebeu a maior quantidade possível de bombons inteiros. Quantos bombons SOBRARAM fora dos grupos?",
        "svg": "",
        "options": ["4 bombons", "5 bombons", "9 bombons", "10 bombons"],
        "correct": 0,
        "hint": "Na tabuada do 9, qual número chega mais perto de 85 sem passar? 9 × 9 = 81!",
        "why": "Dividindo 85 ÷ 9, temos quociente 9 (pois 9 × 9 = 81) e sobram <strong>85 − 81 = 4 bombons</strong> de resto!"
    },
    {
        "id": "5A-06",
        "ano": "5",
        "code": "EF05MA07",
        "topic": "Divisão com Resto",
        "q": "Um grupo de 78 turistas vai atravessar um rio usando barcos que transportam no máximo 8 pessoas por viagem. Qual é o número MÍNIMO de viagens necessárias para atravessar TODOS os 78 turistas?",
        "svg": "",
        "options": ["8 viagens", "9 viagens", "10 viagens", "11 viagens"],
        "correct": 2,
        "hint": "78 ÷ 8 dá 9 barcos cheios (72 pessoas) e sobram 6 turistas na margem! Eles podem ficar para trás?",
        "why": "Fazendo 78 ÷ 8, obtemos 9 viagens cheias (9 × 8 = 72) e sobram 6 turistas. Para levar esses 6 últimos turistas, é preciso <strong>mais 1 viagem</strong>: <strong>9 + 1 = 10 viagens</strong>!"
    },
    {
        "id": "5A-07",
        "ano": "5",
        "code": "EF05MA07",
        "topic": "Divisão com Resto",
        "q": "Em uma divisão, o divisor é 7, o quociente é 12 e o resto é 5. Qual é o valor do DIVIDENDO (o número total que foi dividido)?",
        "svg": "",
        "options": ["65", "84", "89", "91"],
        "correct": 2,
        "hint": "Use a regra da prova real da divisão: Dividendo = Divisor × Quociente + Resto!",
        "why": "Multiplicamos o divisor pelo quociente e somamos o resto: <strong>7 × 12 + 5 = 84 + 5 = 89</strong>!"
    },
    {
        "id": "5A-08",
        "ano": "5",
        "code": "EF05MA07",
        "topic": "Divisão com Resto",
        "q": "Uma padaria de Belém produziu 100 pães de queijo e os coloca em bandejas com 6 unidades cada. Depois de montar todas as bandejas completas possíveis, quantos pães de queijo FALTAM para completar mais uma bandeja cheia com a sobra?",
        "svg": "",
        "options": ["Faltam 2 pães de queijo", "Faltam 4 pães de queijo", "Faltam 16 pães de queijo", "Sobra 1 pão de queijo"],
        "correct": 0,
        "hint": "100 ÷ 6 dá 16 bandejas (96 pães) e sobram 4 pães! Se a bandeja leva 6 e já tem 4, quantos faltam?",
        "why": "Dividindo 100 ÷ 6, temos 16 bandejas completas (16 × 6 = 96) e <strong>sobram 4 pães</strong>. Para formar mais uma bandeja de 6 pães, faltam <strong>6 − 4 = 2 pães de queijo</strong>!"
    },

    # EF05MA05 - Múltiplos, Divisores, Divisibilidade e Fatores Primos (4 questões)
    {
        "id": "5A-09",
        "ano": "5",
        "code": "EF05MA05",
        "topic": "Múltiplos, Divisores e Primos",
        "q": "No pátio da escola, o sino do recreio dos menores toca de 3 em 3 horas e a sirene da quadra toca de 5 em 5 horas. Se os dois tocaram juntos agora, daqui a quantas horas tocarão juntos novamente?",
        "svg": "",
        "options": ["Daqui a 8 horas", "Daqui a 12 horas", "Daqui a 15 horas", "Daqui a 30 horas"],
        "correct": 2,
        "hint": "Procure o primeiro múltiplo comum (MMC) na tabuada do 3 e do 5!",
        "why": "Múltiplos de 3: {3, 6, 9, 12, <strong>15</strong>...}. Múltiplos de 5: {5, 10, <strong>15</strong>...}. O menor múltiplo comum é <strong>15 horas</strong>!"
    },
    {
        "id": "5A-10",
        "ano": "5",
        "code": "EF05MA05",
        "topic": "Múltiplos, Divisores e Primos",
        "q": "Qual dos números abaixo é divisível por 3 e também por 5 ao mesmo tempo?",
        "svg": "",
        "options": ["103", "125", "135", "140"],
        "correct": 2,
        "hint": "Para dividir por 5 tem que terminar em 0 ou 5. Para dividir por 3, a SOMA dos algarismos tem que estar na tabuada do 3!",
        "why": "Testando a soma dos algarismos nos que terminam em 0 ou 5:<br>• 125 → 1 + 2 + 5 = 8 (não divide por 3)<br>• <strong>135 → 1 + 3 + 5 = 9</strong> (9 está na tabuada do 3 e termina em 5!)."
    },
    {
        "id": "5A-11",
        "ano": "5",
        "code": "EF05MA05",
        "topic": "Múltiplos, Divisores e Primos",
        "q": "Qual é a decomposição correta do número 60 em FATORES PRIMOS?",
        "svg": "",
        "options": ["2 × 5 × 6", "2 × 2 × 3 × 5", "4 × 3 × 5", "2 × 3 × 10"],
        "correct": 1,
        "hint": "Cuidado: 4, 6 e 10 NÃO são números primos! Procure a opção que só tem primos (2, 3, 5)!",
        "why": "Os números 6, 4 e 10 não são primos! Na alternativa B, todos os fatores (2, 2, 3, 5) são primos e <strong>2 × 2 × 3 × 5 = 4 × 3 × 5 = 60</strong>!"
    },
    {
        "id": "5A-12",
        "ano": "5",
        "code": "EF05MA05",
        "topic": "Múltiplos, Divisores e Primos",
        "q": "Quais são TODOS os divisores naturais do número 18?",
        "svg": "",
        "options": ["{1, 2, 3, 6, 9, 18}", "{0, 18, 36, 54}", "{1, 2, 3, 4, 6, 9, 18}", "{2, 3, 6, 9}"],
        "correct": 0,
        "hint": "Monte os pares que multiplicados dão 18: 1×18, 2×9 e 3×6!",
        "why": "Pelo macete dos pares: 1 × 18 = 18, 2 × 9 = 18 e 3 × 6 = 18. Colocando em ordem crescente: <strong>{1, 2, 3, 6, 9, 18}</strong>!"
    },

    # EF05MA08 - Números Decimais no Cotidiano (4 questões)
    {
        "id": "5A-13",
        "ano": "5",
        "code": "EF05MA08",
        "topic": "Números Decimais no Cotidiano",
        "q": "Gabriel comprou um lanche de R$ 13,65 na lanchonete de Belém e pagou com uma cédula de R$ 20,00. Quanto ele recebeu de TROCO?",
        "svg": "",
        "options": ["R$ 6,35", "R$ 6,45", "R$ 7,35", "R$ 7,65"],
        "correct": 0,
        "hint": "Arme 20,00 menos 13,65 alinhando vírgula embaixo de vírgula e pedindo emprestado!",
        "why": "Colocando vírgula embaixo de vírgula: <strong>R$ 20,00 − R$ 13,65 = R$ 6,35</strong> (pois 13,65 + 6,35 = 20,00)."
    },
    {
        "id": "5A-14",
        "ano": "5",
        "code": "EF05MA08",
        "topic": "Números Decimais no Cotidiano",
        "q": "Para fazer uma salada de frutas, Dona Sônia comprou 1,6 kg de mamão, 0,75 kg de morango e 1,25 kg de banana. Qual foi o peso total de frutas compradas?",
        "svg": "",
        "options": ["2,16 kg", "3,50 kg", "3,60 kg", "3,75 kg"],
        "correct": 2,
        "hint": "Transforme 1,6 em 1,60 antes de somar com 0,75 e 1,25!",
        "why": "Igualando as casas decimais: <strong>1,60 + 0,75 + 1,25</strong>. Como 0,75 + 1,25 = 2,00 kg, somando com 1,60 kg temos <strong>3,60 kg</strong>!"
    },
    {
        "id": "5A-15",
        "ano": "5",
        "code": "EF05MA08",
        "topic": "Números Decimais no Cotidiano",
        "q": "Um ingresso de cinema estudantil custa R$ 14,50. Quanto custam 4 ingressos iguais a esse?",
        "svg": "",
        "options": ["R$ 46,00", "R$ 56,00", "R$ 58,00", "R$ 60,00"],
        "correct": 2,
        "hint": "Multiplique 4 × 14 reais (= 56) e some com 4 × 50 centavos (= 2 reais)!",
        "why": "Separando reais e centavos: <strong>4 × R$ 14,00 = R$ 56,00</strong> e <strong>4 × R$ 0,50 = R$ 2,00</strong>. Total: 56 + 2 = <strong>R$ 58,00</strong>!"
    },
    {
        "id": "5A-16",
        "ano": "5",
        "code": "EF05MA08",
        "topic": "Números Decimais no Cotidiano",
        "q": "O reservatório tinha 15,5 litros de água pela manhã e, à tarde, foram gastos 6,85 litros. Quantos litros de água restaram no reservatório?",
        "svg": "",
        "options": ["8,65 litros", "8,75 litros", "9,35 litros", "9,65 litros"],
        "correct": 0,
        "hint": "Escreva 15,50 menos 6,85 alinhando vírgula embaixo de vírgula!",
        "why": "Completando com zero à direita: <strong>15,50 − 6,85 = 8,65 litros</strong>!"
    },

    # EF05MA14 - Polígonos e Sólidos Geométricos (4 questões)
    {
        "id": "5A-17",
        "ano": "5",
        "code": "EF05MA14",
        "topic": "Polígonos e Sólidos Geométricos",
        "q": "Observe as placas geométricas abaixo (de 5 lados, 6 lados e 8 lados). Quais são os nomes corretos desses três polígonos, na ordem em que aparecem?",
        "svg": """<svg viewBox="0 0 420 110" width="100%" height="105">
            <polygon points="75,15 115,44 100,90 50,90 35,44" fill="#bae6fd" stroke="#0369a1" stroke-width="3"/>
            <text x="75" y="62" text-anchor="middle" font-weight="bold" font-size="14" fill="#0c4a6e">5 lados</text>
            <polygon points="210,15 248,37 248,78 210,98 172,78 172,37" fill="#bbf7d0" stroke="#15803d" stroke-width="3"/>
            <text x="210" y="62" text-anchor="middle" font-weight="bold" font-size="14" fill="#14532d">6 lados</text>
            <polygon points="330,15 360,15 380,35 380,65 360,85 330,85 310,65 310,35" fill="#fde68a" stroke="#b45309" stroke-width="3"/>
            <text x="345" y="55" text-anchor="middle" font-weight="bold" font-size="14" fill="#78350f">8 lados</text>
        </svg>""",
        "options": [
            "Pentágono, Hexágono e Octógono",
            "Hexágono, Pentágono e Octógono",
            "Pentágono, Heptágono e Decágono",
            "Quadrilátero, Hexágono e Octógono"
        ],
        "correct": 0,
        "hint": "Penta = 5 (como Brasil Pentacampeão!), Hexa = 6, Octo = 8!",
        "why": "Pelos prefixos matemáticos: <strong>5 lados = Pentágono</strong>, <strong>6 lados = Hexágono</strong> e <strong>8 lados = Octógono</strong>!"
    },
    {
        "id": "5A-18",
        "ano": "5",
        "code": "EF05MA14",
        "topic": "Polígonos e Sólidos Geométricos",
        "q": "Observe um CUBO (ou bloco retangular, como uma caixa de sapato). Quantas FACES, quantos VÉRTICES (pontas) e quantas ARESTAS (linhas) ele possui?",
        "svg": """<svg viewBox="0 0 260 120" width="100%" height="115">
            <polygon points="70,35 150,35 180,15 100,15" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="2.5"/>
            <rect x="70" y="35" width="80" height="65" fill="#93c5fd" stroke="#1e3a8a" stroke-width="2.5"/>
            <polygon points="150,35 180,15 180,80 150,100" fill="#60a5fa" stroke="#1e3a8a" stroke-width="2.5"/>
            <line x1="70" y1="100" x2="100" y2="80" stroke="#1e3a8a" stroke-width="1.8" stroke-dasharray="4,4"/>
            <line x1="100" y1="15" x2="100" y2="80" stroke="#1e3a8a" stroke-width="1.8" stroke-dasharray="4,4"/>
            <line x1="100" y1="80" x2="180" y2="80" stroke="#1e3a8a" stroke-width="1.8" stroke-dasharray="4,4"/>
        </svg>""",
        "options": [
            "4 faces, 4 vértices e 8 arestas",
            "6 faces, 6 vértices e 10 arestas",
            "6 faces, 8 vértices e 12 arestas",
            "8 faces, 12 vértices e 6 arestas"
        ],
        "correct": 2,
        "hint": "Pense em um dado de jogo: tem 6 lados (faces), 4 cantos em cima + 4 cantos embaixo (8 vértices) e...",
        "why": "Todo cubo ou bloco retangular tem <strong>6 faces</strong> (como os números de um dado), <strong>8 vértices</strong> (4 cantos em cima + 4 embaixo) e <strong>12 arestas</strong> (4 em cima + 4 embaixo + 4 em pé)!"
    },
    {
        "id": "5A-19",
        "ano": "5",
        "code": "EF05MA14",
        "topic": "Polígonos e Sólidos Geométricos",
        "q": "Uma barraca de acampamento tem o formato de um PRISMA DE BASE TRIANGULAR (2 triângulos nas pontas e 3 retângulos nas laterais). Quantas FACES e quantos VÉRTICES tem essa barraca?",
        "svg": "",
        "options": [
            "4 faces e 4 vértices",
            "5 faces e 5 vértices",
            "5 faces e 6 vértices",
            "6 faces e 9 vértices"
        ],
        "correct": 2,
        "hint": "Some as faces: 2 bases triangulares + 3 paredes retangulares = 5 faces! E nos dois triângulos há 3 + 3 = 6 pontas (vértices)!",
        "why": "No <strong>prisma triangular</strong> (base de 3 lados):<br>• <strong>Faces:</strong> 2 triângulos + 3 retângulos = <strong>5 faces</strong><br>• <strong>Vértices:</strong> 3 pontas na frente + 3 pontas atrás = <strong>6 vértices</strong> (e 9 arestas)!"
    },
    {
        "id": "5A-20",
        "ano": "5",
        "code": "EF05MA14",
        "topic": "Polígonos e Sólidos Geométricos",
        "q": "Qual é a principal diferença entre os POLIEDROS (como prismas e pirâmides) e os CORPOS REDONDOS (como cilindro, cone e esfera)?",
        "svg": "",
        "options": [
            "Os poliedros têm apenas 3 lados e os corpos redondos têm 4 lados.",
            "Os poliedros têm todas as faces planas (não rolam facilmente), enquanto os corpos redondos possuem superfícies curvas e podem rolar.",
            "As pirâmides possuem duas bases iguais e os prismas possuem apenas uma ponta no topo.",
            "O cilindro e o cone não possuem nenhuma base circular."
        ],
        "correct": 1,
        "hint": "Pense em uma caixa de sapato (poliedro) comparada com uma lata de óleo ou bola de futebol (corpos redondos)!",
        "why": "<strong>Poliedros</strong> (prismas e pirâmides) possuem <strong>apenas faces planas</strong> (polígonos). Já os <strong>corpos redondos</strong> (cilindro, cone e esfera) têm superfícies curvas e por isso <strong>rolam</strong>!"
    }
]

html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Desafio do Bombom SAVEAL — Prof. Robert | Município de Belém - AL</title>
<style>
  :root {{
    --bg-dark: #0f172a;
    --bg-card: #ffffff;
    --belem-blue: #1e3a8a;
    --belem-light: #dbeafe;
    --gold: #f59e0b;
    --gold-dark: #b45309;
    --green: #10b981;
    --green-dark: #047857;
    --red: #ef4444;
    --purple: #7e22ce;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; }}
  body {{
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 50%, #311042 100%);
    color: #1e293b;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    overflow-x: hidden;
  }}

  /* TOPBAR INSTITUCIONAL */
  .topbar {{
    background: rgba(255, 255, 255, 0.97);
    border-bottom: 4px solid var(--gold);
    padding: 8px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.35);
    z-index: 20;
  }}
  .brand-left {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .brand-logo {{
    height: 54px;
    width: auto;
    object-fit: contain;
  }}
  .brand-titles h1 {{
    font-size: 1.25rem;
    font-weight: 900;
    color: var(--belem-blue);
    letter-spacing: -0.3px;
    line-height: 1.15;
  }}
  .brand-titles p {{
    font-size: 0.86rem;
    font-weight: 700;
    color: #475569;
  }}
  .brand-titles .prof-badge {{
    display: inline-block;
    background: #fef3c7;
    color: #92400e;
    border: 1.5px solid #f59e0b;
    padding: 1px 8px;
    border-radius: 999px;
    font-weight: 800;
    font-size: 0.8rem;
    margin-top: 2px;
  }}

  /* PLACAR E CONTROLES */
  .scoreboard {{
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }}
  .stat-pill {{
    background: linear-gradient(135deg, #fef3c7, #fde68a);
    border: 2px solid #f59e0b;
    color: #78350f;
    padding: 6px 14px;
    border-radius: 14px;
    font-weight: 900;
    font-size: 1.05rem;
    display: flex;
    align-items: center;
    gap: 6px;
    box-shadow: 0 3px 8px rgba(245,158,11,0.25);
  }}
  .stat-pill.combo {{
    background: linear-gradient(135deg, #dcfce7, #bbf7d0);
    border-color: #10b981;
    color: #065f46;
  }}
  .btn-top {{
    background: var(--belem-blue);
    color: #fff;
    border: none;
    padding: 8px 13px;
    border-radius: 10px;
    font-weight: 800;
    font-size: 0.9rem;
    cursor: pointer;
    transition: transform 0.15s, background 0.2s;
  }}
  .btn-top:hover {{ transform: translateY(-2px); background: #1d4ed8; }}
  .btn-top.gold {{ background: #d97706; }}
  .btn-top.gold:hover {{ background: #b45309; }}

  /* BARRA DE FILTROS (4º ANO / 5º ANO / DESCRITORES) */
  .mode-bar {{
    background: rgba(15, 23, 42, 0.82);
    padding: 8px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    border-bottom: 1px solid rgba(255,255,255,0.15);
  }}
  .mode-tabs {{
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }}
  .mode-btn {{
    background: rgba(255,255,255,0.12);
    color: #e2e8f0;
    border: 2px solid transparent;
    padding: 7px 15px;
    border-radius: 999px;
    font-weight: 800;
    font-size: 0.92rem;
    cursor: pointer;
    transition: all 0.2s;
  }}
  .mode-btn.active {{
    background: #f59e0b;
    color: #0f172a;
    border-color: #fff;
    box-shadow: 0 0 14px rgba(245,158,11,0.6);
  }}
  .filter-select {{
    background: #1e293b;
    color: #fff;
    border: 1.5px solid #64748b;
    padding: 6px 12px;
    border-radius: 10px;
    font-weight: 700;
    font-size: 0.9rem;
  }}

  /* ÁREA PRINCIPAL DO PROJETOR */
  .stage {{
    flex: 1;
    max-width: 1180px;
    width: 100%;
    margin: 14px auto;
    padding: 0 16px;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}

  .question-card {{
    background: #ffffff;
    border-radius: 22px;
    border: 4px solid #60a5fa;
    box-shadow: 0 16px 40px rgba(0,0,0,0.45);
    padding: 22px 26px;
    position: relative;
  }}
  .q-meta {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 14px;
    flex-wrap: wrap;
  }}
  .q-number {{
    background: var(--belem-blue);
    color: #fff;
    padding: 6px 16px;
    border-radius: 999px;
    font-size: 1.1rem;
    font-weight: 900;
  }}
  .q-skill {{
    background: #ede9fe;
    color: #5b21b6;
    border: 2px solid #a855f7;
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 0.98rem;
    font-weight: 800;
  }}
  .q-bombom-tag {{
    background: #fef3c7;
    color: #b45309;
    border: 2px dashed #f59e0b;
    padding: 5px 14px;
    border-radius: 999px;
    font-weight: 900;
    font-size: 0.98rem;
  }}

  .q-text {{
    font-size: 1.52rem;
    line-height: 1.42;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 14px;
  }}

  .q-svg-box {{
    background: #f8fafc;
    border: 2px solid #cbd5e1;
    border-radius: 16px;
    padding: 10px 16px;
    margin-bottom: 16px;
    text-align: center;
  }}

  /* GRADE DE ALTERNATIVAS (A, B, C, D) */
  .options-grid {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 14px;
  }}
  @media (max-width: 780px) {{
    .options-grid {{ grid-template-columns: 1fr; }}
    .q-text {{ font-size: 1.25rem; }}
  }}
  .opt-btn {{
    background: #f8fafc;
    border: 3px solid #94a3b8;
    border-radius: 16px;
    padding: 14px 18px;
    display: flex;
    align-items: center;
    gap: 14px;
    cursor: pointer;
    text-align: left;
    transition: all 0.18s;
  }}
  .opt-btn:hover:not(.disabled) {{
    transform: scale(1.015);
    border-color: var(--belem-blue);
    background: #eff6ff;
    box-shadow: 0 6px 16px rgba(30,58,138,0.18);
  }}
  .opt-letter {{
    width: 46px;
    height: 46px;
    border-radius: 12px;
    background: var(--belem-blue);
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.35rem;
    font-weight: 900;
    flex-shrink: 0;
  }}
  .opt-label {{
    font-size: 1.32rem;
    font-weight: 800;
    color: #1e293b;
  }}

  /* ESTADOS DE RESPOSTA */
  .opt-btn.correct {{
    background: #dcfce7 !important;
    border-color: #059669 !important;
    box-shadow: 0 0 22px rgba(16,185,129,0.55) !important;
    transform: scale(1.02);
  }}
  .opt-btn.correct .opt-letter {{
    background: #059669;
  }}
  .opt-btn.wrong {{
    background: #fee2e2 !important;
    border-color: #dc2626 !important;
    opacity: 0.85;
  }}
  .opt-btn.wrong .opt-letter {{
    background: #dc2626;
  }}
  .opt-btn.eliminated {{
    opacity: 0.32;
    text-decoration: line-through;
    pointer-events: none;
  }}

  /* BARRA DE AÇÕES DA PERGUNTA */
  .action-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-top: 16px;
    flex-wrap: wrap;
  }}
  .btn-action {{
    padding: 10px 18px;
    border-radius: 12px;
    border: none;
    font-weight: 900;
    font-size: 1.0rem;
    cursor: pointer;
    transition: all 0.15s;
  }}
  .btn-hint {{ background: #fef3c7; color: #92400e; border: 2px solid #f59e0b; }}
  .btn-hint:hover {{ background: #fde68a; }}
  .btn-why {{ background: #dbeafe; color: #1e3a8a; border: 2px solid #3b82f6; }}
  .btn-nav {{ background: #10b981; color: #fff; font-size: 1.08rem; padding: 11px 24px; }}
  .btn-nav:hover {{ background: #059669; }}
  .btn-prev {{ background: #475569; color: #fff; }}

  /* CAIXA DE DICA E CAIXA DE EXPLICAÇÃO ("POR QUE É A CERTA?") */
  .hint-box {{
    margin-top: 12px;
    background: #fffbeb;
    border: 2px solid #f59e0b;
    border-radius: 14px;
    padding: 12px 16px;
    color: #92400e;
    font-size: 1.15rem;
    font-weight: 700;
    display: none;
  }}
  .explanation-box {{
    margin-top: 14px;
    background: linear-gradient(135deg, #ecfdf5, #d1fae5);
    border: 3px solid #10b981;
    border-radius: 18px;
    padding: 16px 20px;
    display: none;
    animation: popIn 0.3s ease-out;
  }}
  @keyframes popIn {{
    from {{ transform: translateY(10px); opacity: 0; }}
    to {{ transform: translateY(0); opacity: 1; }}
  }}
  .exp-banner {{
    font-size: 1.35rem;
    font-weight: 900;
    color: #065f46;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .exp-text {{
    font-size: 1.24rem;
    line-height: 1.45;
    color: #064e3b;
    font-weight: 600;
  }}

  /* MAPA DE QUESTÕES INFERIOR */
  .q-map {{
    background: rgba(255,255,255,0.92);
    border-radius: 16px;
    padding: 10px 14px;
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
    justify-content: center;
  }}
  .dot-btn {{
    width: 36px;
    height: 36px;
    border-radius: 10px;
    border: 2px solid #94a3b8;
    background: #fff;
    font-weight: 900;
    font-size: 0.9rem;
    cursor: pointer;
    color: #334155;
  }}
  .dot-btn.current {{
    background: var(--belem-blue);
    color: #fff;
    border-color: #fff;
    transform: scale(1.12);
  }}
  .dot-btn.done-ok {{
    background: #10b981;
    color: #fff;
    border-color: #047857;
  }}
  .dot-btn.done-err {{
    background: #fca5a5;
    color: #7f1d1d;
    border-color: #dc2626;
  }}

  /* MODAL DE SORTEIO DE ALUNO */
  .modal-backdrop {{
    position: fixed;
    inset: 0;
    background: rgba(15,23,42,0.78);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 100;
  }}
  .modal-card {{
    background: #fff;
    border: 4px solid #f59e0b;
    border-radius: 24px;
    padding: 28px 34px;
    max-width: 500px;
    width: 92%;
    text-align: center;
    box-shadow: 0 20px 50px rgba(0,0,0,0.6);
  }}
  .modal-card h2 {{ color: var(--belem-blue); font-size: 1.6rem; margin-bottom: 10px; }}
  .raffle-display {{
    font-size: 2.2rem;
    font-weight: 900;
    color: #b45309;
    background: #fef3c7;
    border: 3px dashed #f59e0b;
    border-radius: 18px;
    padding: 20px;
    margin: 16px 0;
  }}

  /* CONFETES DE BOMBOM */
  .candy-rain {{
    position: fixed;
    top: -40px;
    font-size: 2.2rem;
    pointer-events: none;
    z-index: 90;
    animation: fall linear forwards;
  }}
  @keyframes fall {{
    to {{ transform: translateY(110vh) rotate(360deg); }}
  }}
</style>
</head>
<body>

<!-- TOPBAR INSTITUCIONAL -->
<header class="topbar">
  <div class="brand-left">
    <img src="data:image/svg+xml;base64,{belem_b64}" class="brand-logo" alt="Brasão de Belém - AL">
    <img src="data:image/svg+xml;base64,{nuti_b64}" class="brand-logo" alt="Logo NuTI Belém">
    <div class="brand-titles">
      <h1>DESAFIO DO BOMBOM: MISSÃO SAVEAL 🍬</h1>
      <p>Município de Belém - AL • Projeto NuTI Belém • Preparatório SAVEAL</p>
      <span class="prof-badge">👨‍🏫 Professor Robert</span>
    </div>
  </div>

  <div class="scoreboard">
    <div class="stat-pill" title="Total de Bombons Ganhos pela Turma">
      🍬 Bombons: <span id="bombomCount">0</span>
    </div>
    <div class="stat-pill combo" title="Sequência de Acertos">
      🔥 Combo: <span id="comboCount">0</span>
    </div>
    <button class="btn-top gold" onclick="openRaffle()">🎲 Sortear Aluno da Vez</button>
    <button class="btn-top" onclick="addManualBombom()">+1 🍬 Extra</button>
    <button class="btn-top" onclick="toggleFullScreen()">⛶ Tela Cheia</button>
  </div>
</header>

<!-- SELETOR DE TURMA E HABILIDADE -->
<div class="mode-bar">
  <div class="mode-tabs">
    <button class="mode-btn active" id="tab4" onclick="setGradeMode('4')">📘 4º ANO SAVEAL (20 Questões)</button>
    <button class="mode-btn" id="tab5" onclick="setGradeMode('5')">📙 5º ANO SAVEAL (20 Questões)</button>
    <button class="mode-btn" id="tabAll" onclick="setGradeMode('all')">🌟 Desafio Geral (40 Questões)</button>
  </div>
  <div>
    <select id="skillFilter" class="filter-select" onchange="applySkillFilter()">
      <option value="all">🎯 Filtrar por Descritor / Habilidade (Todos)</option>
    </select>
    <button class="btn-top" style="margin-left:6px; padding:6px 12px;" onclick="shuffleQuestions()">🔀 Embaralhar</button>
  </div>
</div>

<!-- PALCO PRINCIPAL DO PROJETOR -->
<main class="stage">
  <div class="question-card">
    <div class="q-meta">
      <span class="q-number" id="qNumber">QUESTÃO 01 / 20</span>
      <span class="q-skill" id="qSkill">D26 • Porcentagem</span>
      <span class="q-bombom-tag">🍬 Acertou e Explicou = Ganhou Bombom!</span>
    </div>

    <div class="q-text" id="qText">Carregando pergunta...</div>

    <div class="q-svg-box" id="qSvgBox" style="display:none;"></div>

    <div class="options-grid" id="optionsGrid"></div>

    <!-- Dica do Professor Robert -->
    <div class="hint-box" id="hintBox"></div>

    <!-- Explicação Detalhada ("Por que é a certa?") -->
    <div class="explanation-box" id="expBox">
      <div class="exp-banner" id="expBanner">🎉 ACERTOU! GANHOU UM BOMBOM! 🍬</div>
      <div class="exp-text" id="expText"></div>
    </div>

    <div class="action-row">
      <button class="btn-action btn-prev" onclick="prevQuestion()">⬅ Anterior</button>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        <button class="btn-action btn-hint" onclick="useHint()">💡 Dica do Prof. Robert (Eliminar 1)</button>
        <button class="btn-action btn-why" onclick="revealExplanationOnly()">📖 Mostrar Por Que é a Certa</button>
      </div>
      <button class="btn-action btn-nav" onclick="nextQuestion()">Próxima Pergunta ➡</button>
    </div>
  </div>

  <!-- Navegação Rápida 1..20 -->
  <div class="q-map" id="qMap"></div>
</main>

<!-- MODAL SORTEADOR DE ALUNO -->
<div class="modal-backdrop" id="raffleModal" onclick="if(event.target===this)closeRaffle()">
  <div class="modal-card">
    <h2>🎲 Sorteador do Desafio do Bombom</h2>
    <p style="color:#475569; font-weight:600;">Quem vai responder no projetor valendo 1 bombom?</p>
    <div class="raffle-display" id="raffleResult">Clique em Sortear!</div>
    <div style="display:flex; gap:10px; justify-content:center; flex-wrap:wrap;">
      <button class="btn-action btn-nav" onclick="spinRaffle('numero')">🔢 Sortear Nº da Chamada (1 a 35)</button>
      <button class="btn-action btn-hint" onclick="spinRaffle('fileira')">🪑 Sortear Fileira e Lugar</button>
      <button class="btn-action btn-prev" onclick="closeRaffle()">Fechar</button>
    </div>
  </div>
</div>

<script>
const ALL_QUESTIONS = {json.dumps(QUESTIONS, ensure_ascii=False)};
let currentGrade = '4';
let filteredList = [];
let currentIndex = 0;
let bombons = 0;
let combo = 0;
let statusMap = {{}}; // id -> 'ok' | 'err'
let answeredCurrent = false;

// Efeitos Sonoros Sintetizados (Web Audio API - funciona 100% offline!)
const AudioCtx = window.AudioContext || window.webkitAudioContext;
let audioCtx = null;

function playSound(type) {{
  try {{
    if (!audioCtx) audioCtx = new AudioCtx();
    const now = audioCtx.currentTime;
    if (type === 'win') {{
      const notes = [523.25, 659.25, 783.99, 1046.50];
      notes.forEach((freq, i) => {{
        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(freq, now + i * 0.11);
        gain.gain.setValueAtTime(0.22, now + i * 0.11);
        gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.11 + 0.32);
        osc.connect(gain);
        gain.connect(audioCtx.destination);
        osc.start(now + i * 0.11);
        osc.stop(now + i * 0.11 + 0.34);
      }});
    }} else if (type === 'wrong') {{
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = 'sawtooth';
      osc.frequency.setValueAtTime(220, now);
      osc.frequency.linearRampToValueAtTime(150, now + 0.35);
      gain.gain.setValueAtTime(0.16, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.38);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now);
      osc.stop(now + 0.4);
    }} else if (type === 'tick') {{
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(700, now);
      gain.gain.setValueAtTime(0.08, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.05);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now);
      osc.stop(now + 0.06);
    }}
  }} catch (e) {{}}
}}

function launchCandyRain() {{
  const emojis = ['🍬', '🍫', '🎉', '⭐', '🏆', '🍬'];
  for (let i = 0; i < 26; i++) {{
    const el = document.createElement('div');
    el.className = 'candy-rain';
    el.textContent = emojis[Math.floor(Math.random() * emojis.length)];
    el.style.left = Math.random() * 96 + 'vw';
    el.style.animationDuration = (1.6 + Math.random() * 1.6) + 's';
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 3300);
  }}
}}

function populateSkillSelect() {{
  const sel = document.getElementById('skillFilter');
  const base = currentGrade === 'all' ? ALL_QUESTIONS : ALL_QUESTIONS.filter(q => q.ano === currentGrade);
  const seen = new Set();
  sel.innerHTML = '<option value="all">🎯 Filtrar por Descritor / Habilidade (Todos)</option>';
  base.forEach(q => {{
    if (!seen.has(q.code)) {{
      seen.add(q.code);
      const opt = document.createElement('option');
      opt.value = q.code;
      opt.textContent = q.code + ' — ' + q.topic;
      sel.appendChild(opt);
    }}
  }});
}}

function setGradeMode(mode) {{
  currentGrade = mode;
  document.getElementById('tab4').classList.toggle('active', mode === '4');
  document.getElementById('tab5').classList.toggle('active', mode === '5');
  document.getElementById('tabAll').classList.toggle('active', mode === 'all');
  populateSkillSelect();
  filteredList = mode === 'all' ? [...ALL_QUESTIONS] : ALL_QUESTIONS.filter(q => q.ano === mode);
  currentIndex = 0;
  renderQuestion();
}}

function applySkillFilter() {{
  const code = document.getElementById('skillFilter').value;
  const base = currentGrade === 'all' ? ALL_QUESTIONS : ALL_QUESTIONS.filter(q => q.ano === currentGrade);
  filteredList = code === 'all' ? [...base] : base.filter(q => q.code === code);
  currentIndex = 0;
  renderQuestion();
}}

function shuffleQuestions() {{
  for (let i = filteredList.length - 1; i > 0; i--) {{
    const j = Math.floor(Math.random() * (i + 1));
    [filteredList[i], filteredList[j]] = [filteredList[j], filteredList[i]];
  }}
  currentIndex = 0;
  renderQuestion();
}}

function renderQuestion() {{
  const q = filteredList[currentIndex];
  answeredCurrent = false;

  document.getElementById('qNumber').textContent = `QUESTÃO ${{String(currentIndex + 1).padStart(2, '0')}} / ${{String(filteredList.length).padStart(2, '0')}} (${{q.ano}}º Ano)`;
  document.getElementById('qSkill').textContent = `${{q.code}} • ${{q.topic}}`;
  document.getElementById('qText').textContent = q.q;

  const svgBox = document.getElementById('qSvgBox');
  if (q.svg && q.svg.trim() !== '') {{
    svgBox.style.display = 'block';
    svgBox.innerHTML = q.svg;
  }} else {{
    svgBox.style.display = 'none';
    svgBox.innerHTML = '';
  }}

  const hintBox = document.getElementById('hintBox');
  hintBox.style.display = 'none';
  hintBox.innerHTML = `<strong>💡 Dica do Prof. Robert:</strong> ${{q.hint}}`;

  const expBox = document.getElementById('expBox');
  expBox.style.display = 'none';

  const letters = ['A', 'B', 'C', 'D'];
  const grid = document.getElementById('optionsGrid');
  grid.innerHTML = '';

  q.options.forEach((optText, idx) => {{
    const btn = document.createElement('button');
    btn.className = 'opt-btn';
    btn.id = 'opt-' + idx;
    btn.onclick = () => selectOption(idx);
    btn.innerHTML = `
      <span class="opt-letter">${{letters[idx]}}</span>
      <span class="opt-label">${{optText}}</span>
    `;
    grid.appendChild(btn);
  }});

  renderMap();
}}

function selectOption(idx) {{
  const q = filteredList[currentIndex];
  const letters = ['A', 'B', 'C', 'D'];
  const allBtns = document.querySelectorAll('.opt-btn');
  allBtns.forEach(b => b.classList.add('disabled'));

  const correctBtn = document.getElementById('opt-' + q.correct);
  correctBtn.classList.add('correct');

  const expBox = document.getElementById('expBox');
  const expBanner = document.getElementById('expBanner');
  const expText = document.getElementById('expText');

  if (idx === q.correct) {{
    playSound('win');
    launchCandyRain();
    if (!answeredCurrent) {{
      bombons++;
      combo++;
      statusMap[q.id] = 'ok';
      document.getElementById('bombomCount').textContent = bombons;
      document.getElementById('comboCount').textContent = combo;
    }}
    expBanner.innerHTML = `🎉 RESPOSTA CERTA (LETRA ${{letters[q.correct]}})! GANHOU UM BOMBOM! 🍬`;
    expBox.style.borderColor = '#10b981';
  }} else {{
    playSound('wrong');
    const chosenBtn = document.getElementById('opt-' + idx);
    chosenBtn.classList.add('wrong');
    if (!answeredCurrent) {{
      combo = 0;
      statusMap[q.id] = 'err';
      document.getElementById('comboCount').textContent = combo;
    }}
    expBanner.innerHTML = `🔍 QUASE LÁ! A ALTERNATIVA CORRETA É A LETRA ${{letters[q.correct]}}! VEJA POR QUÊ:`;
    expBox.style.borderColor = '#f59e0b';
  }}

  answeredCurrent = true;
  expText.innerHTML = q.why;
  expBox.style.display = 'block';
  renderMap();
}}

function useHint() {{
  const q = filteredList[currentIndex];
  const hintBox = document.getElementById('hintBox');
  hintBox.style.display = 'block';

  const wrongIndices = [0, 1, 2, 3].filter(i => i !== q.correct && !document.getElementById('opt-' + i).classList.contains('eliminated'));
  if (wrongIndices.length > 0) {{
    const drop = wrongIndices[Math.floor(Math.random() * wrongIndices.length)];
    document.getElementById('opt-' + drop).classList.add('eliminated');
  }}
  playSound('tick');
}}

function revealExplanationOnly() {{
  const q = filteredList[currentIndex];
  const letters = ['A', 'B', 'C', 'D'];
  document.getElementById('opt-' + q.correct).classList.add('correct');
  const expBox = document.getElementById('expBox');
  document.getElementById('expBanner').innerHTML = `📖 EXPLICAÇÃO DO PROF. ROBERT — ALTERNATIVA CORRETA: LETRA ${{letters[q.correct]}}`;
  document.getElementById('expText').innerHTML = q.why;
  expBox.style.display = 'block';
}}

function nextQuestion() {{
  if (currentIndex < filteredList.length - 1) {{
    currentIndex++;
  }} else {{
    currentIndex = 0;
  }}
  renderQuestion();
}}

function prevQuestion() {{
  if (currentIndex > 0) {{
    currentIndex--;
    renderQuestion();
  }}
}}

function renderMap() {{
  const map = document.getElementById('qMap');
  map.innerHTML = '';
  filteredList.forEach((q, idx) => {{
    const b = document.createElement('button');
    b.className = 'dot-btn';
    if (idx === currentIndex) b.classList.add('current');
    if (statusMap[q.id] === 'ok') b.classList.add('done-ok');
    if (statusMap[q.id] === 'err') b.classList.add('done-err');
    b.textContent = idx + 1;
    b.onclick = () => {{ currentIndex = idx; renderQuestion(); }};
    map.appendChild(b);
  }});
}}

function addManualBombom() {{
  bombons++;
  document.getElementById('bombomCount').textContent = bombons;
  playSound('win');
  launchCandyRain();
}}

function openRaffle() {{
  document.getElementById('raffleModal').style.display = 'flex';
}}
function closeRaffle() {{
  document.getElementById('raffleModal').style.display = 'none';
}}
function spinRaffle(type) {{
  const disp = document.getElementById('raffleResult');
  let count = 0;
  const interval = setInterval(() => {{
    playSound('tick');
    if (type === 'numero') {{
      const n = Math.floor(Math.random() * 35) + 1;
      disp.textContent = `Nº ${{String(n).padStart(2, '0')}} da Chamada!`;
    }} else {{
      const f = Math.floor(Math.random() * 5) + 1;
      const c = Math.floor(Math.random() * 6) + 1;
      disp.textContent = `${{f}}ª Fileira • ${{c}}ª Carteira!`;
    }}
    count++;
    if (count > 14) {{
      clearInterval(interval);
      playSound('win');
    }}
  }}, 75);
}}

function toggleFullScreen() {{
  if (!document.fullscreenElement) {{
    document.documentElement.requestFullscreen().catch(() => {{}});
  }} else {{
    document.exitFullscreen().catch(() => {{}});
  }}
}}

// Atalhos de teclado para o Professor Robert usar no projetor
document.addEventListener('keydown', (e) => {{
  const key = e.key.toUpperCase();
  if (['A', 'B', 'C', 'D'].includes(key)) {{
    selectOption(['A', 'B', 'C', 'D'].indexOf(key));
  }} else if (e.key === 'ArrowRight') {{
    nextQuestion();
  }} else if (e.key === 'ArrowLeft') {{
    prevQuestion();
  }} else if (key === 'H') {{
    useHint();
  }} else if (key === 'E') {{
    revealExplanationOnly();
  }}
}});

// Inicializa no modo 4º Ano
setGradeMode('4');
</script>
</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Minigame HTML5 gerado com sucesso em:", OUT_HTML)
