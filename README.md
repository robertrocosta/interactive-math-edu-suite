# Suíte Educacional Interativa de Matemática (ENEM Quiz + SAVEAL Game + Batalha Web)

![HTML5](https://img.shields.io/badge/Frontend-HTML5%20%7C%20CSS3%20%7C%20JS-B45309)
![Python](https://img.shields.io/badge/Geradores-Python%20%7C%20Matplotlib%20%7C%20SVG-3776AB?logo=python&logoColor=white)
![Offline](https://img.shields.io/badge/Uso-100%25%20Offline%20Standalone-047857)
![License](https://img.shields.io/badge/Licen%C3%A7a-MIT-6D28D9)

> **English Summary:** Suite of three 100% offline interactive Mathematics educational web applications and vector figure generators: (1) an ENEM Math Rapid Practice quiz (**60** mathematically verified items across 12 modules with 16 inline SVGs and touch scratchpad), (2) a classroom projector minigame (**40** commented questions with WebAudio sound synthesis), and (3) a live tournament bracket web app (`math_battle_arena/`, **56** tiered challenges).

---

## 1. Visão Geral dos 3 Módulos Integrados

Em vez de fragmentar projetos educacionais em múltiplos micro-repositórios, esta suíte consolida três aplicações complementares voltadas ao ensino de Matemática e Raciocínio Lógico sem dependência de internet:

1. **`enem_math_quiz/` — Prática Rápida ENEM Matemática:**
   - `gerar_quiz_enem.py` (`2.862` linhas): valida matematicamente e compila um quiz HTML5 standalone com **60 questões** distribuídas 1-a-1 em **12 módulos** (`M01` a `M12`), 16 diagramas SVG gerados programaticamente, atalhos de teclado e *canvas* de rascunho para toque/caneta/mouse.
   - `gerar_figuras_enem.py` (`702` linhas): gera 10 pranchas didáticas vetoriais em PDF Type 42 com Matplotlib.
2. **`saveal_projector_game/` — Desafio do Bombom (Simulador de Projetor — 4º e 5º Ano):**
   - `gerar_minigame_saveal.py`: gera aplicativo HTML5 standalone com **40 questões comentadas** (`20` para 4º ano e `20` para 5º ano alinhadas aos descritores), efeitos sonoros sintetizados via **WebAudio API**, animações visuais e modo interativo para projetor.
   - `gerar_figuras_saveal.py`: gera pranchas vetoriais de porcentagem, malhas quadriculadas, polígonos e planificações 3D.
3. **`math_battle_arena/` — Arena de Torneio e Chaveamento Matemático:**
   - Web App estático (`index.html`, `script.js`, `style.css`) usado originalmente na I Copa Intermunicipal de Matemática NuTI/AMA (Jan/2026), com banco de **56 questões** em três níveis de dificuldade (fácil, médio, difícil), cronômetro, placar por equipe e geração automática de chaves.

---

## 2. Stack Técnica

- **Front-end Web:** HTML5, CSS3, JavaScript (ES6+), Canvas API, WebAudio API, SVG vetorial
- **Geração & Validação:** Python, NumPy, Matplotlib (exportação vetorial PDF Type 42)

---

## 3. Como Executar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Gerar Quiz ENEM HTML5 offline + pranchas vetoriais
python3 enem_math_quiz/gerar_quiz_enem.py
python3 enem_math_quiz/gerar_figuras_enem.py

# Gerar Minigame SAVEAL HTML5 standalone + pranchas vetoriais
python3 saveal_projector_game/gerar_minigame_saveal.py
python3 saveal_projector_game/gerar_figuras_saveal.py

# Abrir Arena de Torneio diretamente no navegador
xdg-open math_battle_arena/index.html  # ou abra o arquivo no navegador
```

---

## 4. Sanitização Aplicada

- **Zero dados de alunos (LGPD):** nenhuma lista de presença, nome ou foto de estudante foi incluída.
- Substituídos arquivos de logotipos locais absolutos por emblemas SVG neutros gerados em código para garantir portabilidade total.

---

## 5. Licença

Código distribuído sob licença **MIT**.
