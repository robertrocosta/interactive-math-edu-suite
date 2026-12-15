// --- BANCO DE DADOS (Não esqueça de colocar suas imagens na pasta 'img') ---
const questionsData = [
    // --- NÍVEL FÁCIL: Expressões Numéricas ---
    // --- CONFRONTO 6 ---

    // RODADA 1 (FÁCIL)
    // ATENÇÃO: Salve sua imagem na pasta 'img' com o nome 'confronto6_q1.jpg'
    { id: 2001, difficulty: 'facil', text: "Na figura abaixo, qual é o diâmetro do círculo?", answer: "6 cm", image: "img/img-confronto6_q1.png" },
    
    { id: 2002, difficulty: 'facil', text: "2^4 + 2^2 + 2^0 =", answer: "21", image: null },
    { id: 2003, difficulty: 'facil', text: "Qual é o valor de (36 ÷ 6) x 2 - 4?", answer: "8", image: null },
    { id: 2004, difficulty: 'facil', text: "Qual é o valor de 7 + 3 x (6 - 2)?", answer: "19", image: null },
    { id: 2005, difficulty: 'facil', text: "3^2 + 4^2 =", answer: "25", image: null },
    { id: 2006, difficulty: 'facil', text: "Qual é o valor de 14 - 12 ÷ 4 x 3?", answer: "5", image: null },
    { id: 2007, difficulty: 'facil', text: "Qual é o valor de 8 x 4 + 6 ÷ 2?", answer: "35", image: null },
    { id: 2008, difficulty: 'facil', text: "√(100 - 36) =", answer: "8", image: null },

    // RODADA 2 (MÉDIO)
    { id: 2020, difficulty: 'medio', text: "Um paralelogramo tem base 16 cm e altura 4 cm. Qual é o valor do perímetro de um quadrado que possui a mesma área do paralelogramo?", answer: "32 cm", image: null },
    { id: 2021, difficulty: 'medio', text: "Qual é a área de um quadrado cujo perímetro é 40 cm?", answer: "100 cm²", image: null },
    { id: 2022, difficulty: 'medio', text: "De quantos modos Esmeralda pode ir ao Shopping se ela possui 5 blusas, 3 calças, 2 saias e 3 pares de tênis?", answer: "75 modos", image: null },
    { id: 2023, difficulty: 'medio', text: "Eu sou o menor número natural que quando dividido por 3 deixo resto 2, quando dividido por 4 deixo resto 3 e quando dividido por 5 deixo resto 4. Quem sou eu?", answer: "59", image: null },

    // RODADA 3 (DIFÍCIL)
    { id: 2030, difficulty: 'dificil', text: "Entre 1 e 100 quantos são os números ímpares que são múltiplos de 3 que não são múltiplos de 9?", answer: "11", image: null },
    { id: 2031, difficulty: 'dificil', text: "Um livro tem 200 páginas. Quantos algarismos foram usados para numerar todas as páginas?", answer: "492", image: null },
    
        // --- CONFRONTO 7 ---

    // RODADA 1 (FÁCIL)
    { id: 2101, difficulty: 'facil', text: "10^5 ÷ 10^4 =", answer: "10", image: null },
    { id: 2102, difficulty: 'facil', text: "Qual é o valor de 20 - 5 + 3 x 2?", answer: "21", image: null },
    { id: 2103, difficulty: 'facil', text: "Qual é o valor de 9 x (7 - 4) ÷ 3?", answer: "9", image: null },
    { id: 2104, difficulty: 'facil', text: "9^2 - 80 =", answer: "1", image: null },
    { id: 2105, difficulty: 'facil', text: "Qual é o valor de 16 ÷ 8 + 5 x 3?", answer: "17", image: null },
    { id: 2106, difficulty: 'facil', text: "Qual é o valor de 30 - 4 x 5 + 6?", answer: "16", image: null },
    { id: 2107, difficulty: 'facil', text: "√4 x √4 x √4 =", answer: "8", image: null },
    { id: 2108, difficulty: 'facil', text: "2^3 x 2^1 =", answer: "16", image: null },

    // RODADA 2 (MÉDIO)
    { id: 2120, difficulty: 'medio', text: "Qual é a área de um retângulo com dimensões 9 cm por 11 cm?", answer: "99 cm²", image: null },
    { id: 2121, difficulty: 'medio', text: "Quantos graus tem cada ângulo de um triângulo equilátero?", answer: "60°", image: null },
    
    // ATENÇÃO: Salve a imagem do triângulo (base 8, altura 10) na pasta 'img' com este nome:
    { id: 2122, difficulty: 'medio', text: "Na figura abaixo, qual é a área do triângulo?", answer: "40 cm²", image: "img/img-confronto7_r2_q3.png" },
    
    { id: 2123, difficulty: 'medio', text: "Um losango tem lado de 5 cm. Qual é seu perímetro?", answer: "20 cm", image: null },

    // RODADA 3 (DIFÍCIL)
    { id: 2130, difficulty: 'dificil', text: "João mente às segundas, terças e quartas. Jonas mente às quintas, sextas e sábados. Nos outros dias dizem a verdade. Um dia, ambos disseram: 'Ontem eu menti'. Que dia é hoje?", answer: "Quinta-feira", image: null },
    { id: 2131, difficulty: 'dificil', text: "Um tanque possui uma torneira que o enche em 4 horas e um ralo que o esvazia em 5 horas. Se o tanque estiver vazio e ambos forem abertos simultaneamente, em quanto tempo o tanque ficará cheio?", answer: "20 horas", image: null },

        // --- CONFRONTO 8 ---

    // RODADA 1 (FÁCIL)
    { id: 2201, difficulty: 'facil', text: "√16 + √4 - √1 =", answer: "5", image: null },
    { id: 2202, difficulty: 'facil', text: "Qual é o valor de 5 + 9 x 2 - 7?", answer: "16", image: null },
    { id: 2203, difficulty: 'facil', text: "Qual é o valor de 48 ÷ (4 + 4) - 2?", answer: "4", image: null },
    { id: 2204, difficulty: 'facil', text: "1000 ÷ 10 ÷ 10 =", answer: "10", image: null },
    { id: 2205, difficulty: 'facil', text: "Qual é o valor de 6 x 8 - 15 ÷ 3?", answer: "43", image: null },
    { id: 2206, difficulty: 'facil', text: "Qual é o valor de 13 + 7 - 4 x 2?", answer: "12", image: null },
    { id: 2207, difficulty: 'facil', text: "1^2 + 2^2 + 0^2 =", answer: "5", image: null },
    { id: 2208, difficulty: 'facil', text: "√225 ÷ 5 =", answer: "3", image: null },

    // RODADA 2 (MÉDIO)
    { id: 2220, difficulty: 'medio', text: "Quantos lados tem um decágono?", answer: "10 lados", image: null },
    { id: 2221, difficulty: 'medio', text: "Um trapézio tem bases de 3 cm e 7 cm e altura 4 cm. Qual é sua área?", answer: "20 cm²", image: null },
    { id: 2222, difficulty: 'medio', text: "Calcule o perímetro de um pentágono regular com lado de 4 cm.", answer: "20 cm", image: null },
    { id: 2223, difficulty: 'medio', text: "Um quadrado tem perímetro de 36 cm. Qual é seu lado?", answer: "9 cm", image: null },

    // RODADA 3 (DIFÍCIL)
    { id: 2230, difficulty: 'dificil', text: "Dobrando-se uma folha de papel quadrada ao meio, obtém-se um retângulo de perímetro 24 cm. Qual era a área da folha original?", answer: "64 cm²", image: null },
    { id: 2231, difficulty: 'dificil', text: "Qual é o algarismo das unidades de 2^2026 + 0^2026 + 2^2026 + 6^2026?", answer: "4", image: null },

        // --- CONFRONTO 9 ---

    // RODADA 1 (FÁCIL)
    { id: 2301, difficulty: 'facil', text: "(3 + 3)^2 ÷ 6 =", answer: "6", image: null },
    { id: 2302, difficulty: 'facil', text: "Qual é o valor de 24 ÷ 3 x 2 + 5?", answer: "21", image: null },
    { id: 2303, difficulty: 'facil', text: "Qual é o valor de 3 x (9 - 2) + 8?", answer: "29", image: null },
    { id: 2304, difficulty: 'facil', text: "√(25 + 11) =", answer: "6", image: null },
    { id: 2305, difficulty: 'facil', text: "Qual é o valor de 32 - 8 ÷ 4 x 2?", answer: "28", image: null },
    { id: 2306, difficulty: 'facil', text: "Qual é o valor de 5 + 6 x (4 - 1)?", answer: "23", image: null },
    { id: 2307, difficulty: 'facil', text: "(9 x 8 x 7)^0 + 9 =", answer: "10", image: null },
    { id: 2308, difficulty: 'facil', text: "√64 - √16 =", answer: "4", image: null },

    // RODADA 2 (MÉDIO)
    { id: 2320, difficulty: 'medio', text: "Um caracol sobe um muro de 10 metros. Durante o dia ele sobe 3 metros, mas à noite escorrega 2 metros. Quantos dias ele levará para atingir o topo do muro?", answer: "8 dias", image: null },
    
    { id: 2321, difficulty: 'medio', text: "Em um triângulo equilátero ABC, qual é o valor do ângulo interno em B?", answer: "60°", image: null },
    
    { id: 2322, difficulty: 'medio', text: "Calcule o perímetro de um triângulo com lados 7 cm, 9 cm e 12 cm.", answer: "28 cm", image: null },
    { id: 2323, difficulty: 'medio', text: "Um paralelogramo tem área de 48 cm² e base de 8 cm. Qual é sua altura?", answer: "6 cm", image: null },

    // RODADA 3 (DIFÍCIL)
    { id: 2330, difficulty: 'dificil', text: "Calcule o último dígito da soma 1! + 2! + 3! + ... + 2026! (Lembrete: n! é fatorial).", answer: "3", image: null },
    { id: 2331, difficulty: 'dificil', text: "Uma melancia pesa 10 kg e 99% do seu peso é água. Após ficar exposta ao sol por um tempo, parte da água evapora e a água passa a representar 98% do peso total. Qual é o novo peso da melancia?", answer: "5 kg", image: null },

];

// --- APP CONTROLLER (Navegação Geral) ---
const app = {
    goToScreen: (screenId) => {
        document.querySelectorAll('section').forEach(s => s.classList.add('hidden'));
        document.getElementById(screenId).classList.remove('hidden');
        const nav = document.getElementById('top-nav');
        if (screenId === 'setup-screen') nav.classList.add('hidden');
        else nav.classList.remove('hidden');
    }
};

// --- GERENCIADOR DE TORNEIO ---
class TournamentManager {
    constructor() {
        this.teams = [];
        this.matches = [];
        this.currentMatchIndex = 0;
        this.usedQuestionIds = new Set(); 
        this.loserPool = [];
    }

    addTeam() {
        const input = document.getElementById('new-team-name');
        const name = input.value.trim();
        if (name) {
            this.teams.push({ name: name, score: 0, status: 'active', lastScore: 0 });
            this.updateTeamList();
            input.value = '';
            input.focus();
        }
    }

    // --- FUNÇÕES ATUALIZADAS PARA CONTROLE MANUAL ---

    updateTeamList() {
        const list = document.getElementById('team-list');
        list.innerHTML = this.teams.map((t, index) => `
            <li style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 5px; background: #1e293b; padding: 10px; border-radius: 5px;">
                <span style="font-size: 1.2rem;">${index + 1}. ${t.name}</span>
                <div style="display: flex; align-items: center;">
                    ${index > 0 ? `<button onclick="tournament.moveTeam(${index}, -1)" style="cursor:pointer; background:none; border:none; color:#22d3ee; font-size: 1.2rem; padding: 0 5px;">⬆</button>` : ''}
                    ${index < this.teams.length - 1 ? `<button onclick="tournament.moveTeam(${index}, 1)" style="cursor:pointer; background:none; border:none; color:#22d3ee; font-size: 1.2rem; padding: 0 5px;">⬇</button>` : ''}
                    <button onclick="tournament.removeTeam('${t.name}')" style="cursor:pointer; background:none; border:none; color:#f87171; font-size: 1.2rem; margin-left: 10px;">🗑</button>
                </div>
            </li>
        `).join('');
    }

    // NOVA FUNÇÃO: Troca a posição das equipes na lista
    moveTeam(index, direction) {
        if (index + direction < 0 || index + direction >= this.teams.length) return;
        
        const temp = this.teams[index];
        this.teams[index] = this.teams[index + direction];
        this.teams[index + direction] = temp;
        
        this.updateTeamList();
    }

    removeTeam(name) {
        this.teams = this.teams.filter(t => t.name !== name);
        this.updateTeamList();
    }

    startTournament() {
        if (this.teams.length < 2) {
            alert("Mínimo de 2 equipes!");
            return;
        }

        // 1. Lê as configurações dos inputs (Qtd e Pontos)
        this.config = {
            facil: parseInt(document.getElementById('conf-facil')?.value) || 4,
            medio: parseInt(document.getElementById('conf-medio')?.value) || 2,
            dificil: parseInt(document.getElementById('conf-dificil')?.value) || 2,
            ptsFacil: parseInt(document.getElementById('pts-facil')?.value) || 2,
            ptsMedio: parseInt(document.getElementById('pts-medio')?.value) || 4,
            ptsDificil: parseInt(document.getElementById('pts-dificil')?.value) || 8
        };

        // 2. Verifica se é Sorteio ou Manual
        const modeInput = document.getElementById('bracket-mode');
        const mode = modeInput ? modeInput.value : 'random'; // Padrão 'random' se não achar o select

        const modeName = mode === 'manual' ? 'MANUAL (Sequência da Lista)' : 'ALEATÓRIO (Sorteio)';

        if (confirm(`Iniciar Torneio no modo: ${modeName}?`)) {
            this.usedQuestionIds.clear();

            // Só embaralha se for modo aleatório. 
            // Se for manual, respeita a ordem que você deixou na lista (1 vs 2, 3 vs 4...)
            if (mode === 'random') {
                this.teams.sort(() => Math.random() - 0.5);
            }

            this.generateBracket();
            app.goToScreen('bracket-screen');
        }
    }

    generateBracket() {
        this.matches = [];
        const activeTeams = this.teams.filter(t => t.status === 'active');
        
        for (let i = 0; i < activeTeams.length; i += 2) {
            if (i + 1 < activeTeams.length) {
                this.matches.push({ teamA: activeTeams[i], teamB: activeTeams[i+1] });
            } else {
                alert(`Equipe ${activeTeams[i].name} avança automaticamente (BYE).`);
            }
        }
        this.currentMatchIndex = 0;
        this.updateBracketDisplay();
    }

    updateBracketDisplay() {
        const container = document.getElementById('bracket-display');
        container.innerHTML = this.matches.map((m, i) => {
            const currentClass = i === this.currentMatchIndex ? 'current' : '';
            return `<div class="match-card ${currentClass}">
                <strong>BATALHA ${i+1}</strong><br>
                <span style="color:var(--team-a)">${m.teamA.name}</span> <br>vs<br> <span style="color:var(--team-b)">${m.teamB.name}</span>
            </div>`;
        }).join('');
    }

    startNextMatch() {
        if (this.currentMatchIndex < this.matches.length) {
            const match = this.matches[this.currentMatchIndex];
            battle.initMatch(match.teamA, match.teamB);
            app.goToScreen('game-screen');
        } else {
            this.processNextRound();
        }
    }

    endMatch() {
        this.currentMatchIndex++;
        app.goToScreen('bracket-screen');
        this.updateBracketDisplay();
    }

    processNextRound() {
        let survivors = this.teams.filter(t => t.status === 'active');
        
        if (survivors.length === 1) {
            document.getElementById('champion-name').innerText = survivors[0].name;
            app.goToScreen('champion-screen');
            return;
        }

        const isPowerOfTwo = (n) => (n & (n - 1)) === 0;
        if (!isPowerOfTwo(survivors.length)) {
            this.loserPool.sort((a, b) => b.lastScore - a.lastScore);
            let target = 2;
            while (target <= survivors.length) target *= 2;
            
            const needed = target - survivors.length;
            const repescados = [];
            for(let i=0; i<needed; i++) {
                if(this.loserPool.length) {
                    const t = this.loserPool.shift();
                    t.status = 'active';
                    repescados.push(t);
                    survivors.push(t);
                }
            }
            if(repescados.length) alert(`REPESCAGEM: ${repescados.map(t=>t.name).join(', ')}`);
        }

        this.loserPool = [];
        this.generateBracket();
        this.updateBracketDisplay();
    }

    recordLoss(team, score) {
        team.status = 'eliminated';
        team.lastScore = score;
        this.loserPool.push(team);
    }
}


// --- MOTOR DA BATALHA ---
class BattleManager {
    constructor() {
        this.scores = { A: 0, B: 0 };
        this.history = [];
        this.currentStep = -1;
        this.timerInterval = null;
        this.timerValue = 0;
        this.isTimerRunning = false;
        this.justPaused = false;
    }
    
    //Função auxiliar para formatar frações (simples e compostas), expoentes e desigualdades
    formatText(text) {
        if (!text) return "";
        
        let formatted = text;

        //1. Formata Desigualdades
        formatted = formatted.replace(/>=/g, '&ge;'); 
        formatted = formatted.replace(/<=/g, '&le;'); 

        //2. Formata Expoentes (simples e complexos)
        formatted = formatted.replace(/\^\{([^}]+)\}/g, '<sup>$1</sup>');
        formatted = formatted.replace(/\^(\d+|[a-zA-Z])/g, '<sup>$1</sup>');

        //3. Formata Frações (AGORA COM SUPORTE A FRAÇÕES DENTRO DE FRAÇÕES)
        //O laço while garante que ele resolva primeiro a fração de dentro ([1/2]) 
        //e depois a de fora ([1 / ...])
        while (formatted.match(/\[([^\[\]]+)\/([^\[\]]+)\]/)) {
            formatted = formatted.replace(/\[([^\[\]]+)\/([^\[\]]+)\]/g, '<span class="frac"><span class="top">$1</span><span class="symbol">/</span><span class="bottom">$2</span></span>');
        }

        return formatted;
    }

    initMatch(teamA, teamB) {
        this.teamA = teamA;
        this.teamB = teamB;
        this.scores = { A: 0, B: 0 };
        this.history = [];
        this.currentStep = -1;
        
        document.getElementById('name-a').innerText = teamA.name;
        document.getElementById('name-b').innerText = teamB.name;
        this.updateScoreboard();
        
        this.nextStep();
    }

    nextStep() {
        this.currentStep++;
        if (this.currentStep < this.history.length) {
            this.loadStepFromHistory(this.history[this.currentStep]);
        } else {
            this.generateNewStep();
        }
    }

    prevStep() {
        if (this.currentStep > 0) {
            this.currentStep--;
            this.loadStepFromHistory(this.history[this.currentStep]);
        }
    }
    
        // --- FUNÇÃO PARA TROCAR PERGUNTA SEM GASTAR RODADA ---
    swapQuestion() {
        // 1. Segurança: Só pode trocar se estiver na tela atual (não no passado)
        if (this.currentStep < this.history.length - 1) {
            alert("Você não pode trocar uma pergunta que já passou! Volte para a atual.");
            return;
        }

        // 2. Pega as configurações da pergunta atual
        const currentState = this.history[this.currentStep];
        
        // 3. Sorteia uma NOVA pergunta com a mesma dificuldade
        const newQ = this.getUniqueQuestion(currentState.difficulty);
        if (!newQ) return; // Se acabaram as perguntas, para.

        // 4. SUBSTITUI a pergunta no histórico (mantendo a fase e o passo)
        currentState.question = newQ;
        
        // Reseta quem responde (para ter que apertar o botão de novo)
        // Se quiser manter a mesma equipe selecionada, apague a linha abaixo:
        currentState.owner = null; 
        
        // 5. Recarrega a tela com a nova pergunta
        this.loadStepFromHistory(currentState);
    }
    

    generateNewStep() {
        // 1. Pega configurações
        const qtdFacil = (tournament.config && tournament.config.facil) ? tournament.config.facil : 4;
        const qtdMedio = (tournament.config && tournament.config.medio) ? tournament.config.medio : 2;
        const qtdDificil = (tournament.config && tournament.config.dificil) ? tournament.config.dificil : 2;

        // 2. Calcula limites
        const limitPhase1 = qtdFacil;
        const limitPhase2 = qtdFacil + qtdMedio;
        const limitPhase3 = qtdFacil + qtdMedio + qtdDificil;

        // --- LÓGICA DE PAUSAS (INTERVALOS) ---

        // A. PAUSA DE MUDANÇA DE FASE (FÁCIL -> MÉDIA)
        // Se chegamos exatamente no limite da fase fácil
        if (this.currentStep === limitPhase1 && !this.justPaused) {
            this.showIntermission("FIM DA FASE FÁCIL", "Prepare-se para iniciar a FASE MÉDIA.");
            this.justPaused = true;
            this.currentStep--; // Mantém o passo travado aqui até você clicar em continuar
            return;
        }

        // B. PAUSA DE MUDANÇA DE FASE (MÉDIA -> DIFÍCIL)
        // Se chegamos exatamente no limite da fase média
        if (this.currentStep === limitPhase2 && !this.justPaused) {
            this.showIntermission("FIM DA FASE MÉDIA", "Prepare-se para iniciar a FASE FINAL (DIFÍCIL).");
            this.justPaused = true;
            this.currentStep--;
            return;
        }

        // C. PAUSA DE TROCA DE ALUNOS (DENTRO DA FASE FÁCIL)
        // A cada 2 perguntas (pares), exceto se for a transição de fase (já tratada acima)
        if (this.currentStep > 0 && this.currentStep < limitPhase1 && this.currentStep % 2 === 0 && !this.justPaused) {
            this.showIntermission("Troca de Dupla (Fácil)", "Chamando próximos alunos...");
            this.justPaused = true;
            this.currentStep--;
            return;
        }

        // D. PAUSA DE TROCA DE ALUNOS (DENTRO DA FASE MÉDIA)
        // A cada 1 pergunta (sempre), exceto a primeira da fase (pois já teve a pausa de transição antes dela)
        if (this.currentStep > limitPhase1 && this.currentStep < limitPhase2 && !this.justPaused) {
             this.showIntermission("Troca de Dupla (Média)", "Chamando próximos alunos...");
             this.justPaused = true;
             this.currentStep--;
             return;
        }

        this.justPaused = false; // Reseta a trava se passou das pausas

        // --- FIM DA LÓGICA DE PAUSAS ---

        // 3. Define a Fase Real
        let phase = 1;
        let diff = 'facil';
        
        if (this.currentStep < limitPhase1) { 
            phase = 1; 
            diff = 'facil'; 
        }
        else if (this.currentStep < limitPhase2) { 
            phase = 2; 
            diff = 'medio'; 
        }
        else if (this.currentStep < limitPhase3) { 
            phase = 3; 
            diff = 'dificil'; 
        }
        else {
            this.finishMatch();
            return;
        }

        // 4. Sorteia e Carrega
        const q = this.getUniqueQuestion(diff);
        if (!q) return;

        const stepState = {
            question: q,
            phase: phase,
            difficulty: diff,
            owner: null,
            isHardMode: (phase === 3)
        };

        if (phase === 3) {
            const hardStepIndex = this.currentStep - limitPhase2; 
            stepState.owner = (hardStepIndex % 2 === 0) ? 'A' : 'B';
        }

        this.history.push(stepState);
        this.loadStepFromHistory(stepState);
    }


    // --- NOVA FUNÇÃO PARA EXIBIR A TELA DE INTERVALO ---
    showIntermission(title, subtitle) {
        // Esconde tudo e mostra mensagem de espera
        this.resetUI();
        document.getElementById('q-header').innerText = title;
        document.getElementById('q-text').innerHTML = `<span style='color: #facc15'>${subtitle}</span>`;
        
        // Cria botão de continuar dinamicamente ou usa um existente
        // Vamos usar a área de texto para injetar um botão grande
        const btnContinue = `<br><br><button onclick="battle.nextStep()" style="padding: 20px 40px; font-size: 1.5rem; background: #22c55e; color: white; border: none; border-radius: 10px; cursor: pointer; box-shadow: 0 4px 15px rgba(0,0,0,0.3);">▶ PRÓXIMA DUPLA / RODADA</button>`;
        
        document.getElementById('q-text').innerHTML += btnContinue;
        
        // Para o timer
        this.stopTimer();
        document.getElementById('timer').innerText = "--:--";
    }


    loadStepFromHistory(state) {
        this.stopTimer();
        this.resetUI();
        this.currentQ = state.question; 
        
        // Configura textos
        const phaseLabel = document.getElementById('phase-label');
        if (state.phase === 1) phaseLabel.innerText = "FASE 1: FÁCIL (45s)";
        if (state.phase === 2) phaseLabel.innerText = "FASE 2: MÉDIA (120s)";
        if (state.phase === 3) phaseLabel.innerText = "FASE FINAL: ARRISCAR OU PASSAR (300s)";

        //Note que mudamos para innerHTML e usamos a função this.formatText
        document.getElementById('q-text').innerHTML = this.formatText(state.question.text);

        
        // Imagem
        const imgDiv = document.getElementById('img-container');
        const imgTag = document.getElementById('q-img');
        if (state.question.image) {
            imgTag.src = state.question.image;
            imgDiv.style.display = 'block';
        } else {
            imgDiv.style.display = 'none';
        }

        // LÓGICA DE TIMER E SELEÇÃO
        if (state.phase === 1 || state.phase === 2) {
            document.getElementById('q-header').innerText = "Questão na Tela - Valendo!";
            document.getElementById('team-selector').classList.remove('hidden');
            this.clearHighlights();
            
            // 1. O TIMER COMEÇA AUTOMATICAMENTE AGORA (MUDANÇA SOLICITADA)
            const initialTime = (state.phase === 1) ? 45 : 120;
            this.startTimer(initialTime);

        } else if (state.phase === 3) {
            this.setupHardMode(state.owner);
        }
    }

    // --- SELEÇÃO MANUAL COM BÔNUS DE 15 SEGUNDOS ---
    selectActiveTeam(teamId) {
        document.getElementById('team-selector').classList.add('hidden');
        this.highlightTeam(teamId);
        document.getElementById('q-header').innerText = `Respondendo: Equipe ${teamId}`;
        this.currentQ.currentOwner = teamId; 
        
        // 2. ADICIONA 15 SEGUNDOS AO TEMPO ATUAL (MUDANÇA SOLICITADA)
        this.timerValue += 0;
        this.updateTimerDisplay();
        
        // Garante que o timer continue rodando (caso estivesse pausado)
        if (!this.isTimerRunning) this.startTimer(this.timerValue);
        
        document.getElementById('btn-reveal').classList.remove('hidden');
    }

    setupHardMode(teamId) {
        this.highlightTeam(teamId);
        this.currentQ.currentOwner = teamId;
        document.getElementById('q-header').innerText = `DESAFIO para Equipe ${teamId}`;
        
        document.getElementById('hard-mode-controls').classList.remove('hidden');
        document.querySelector('.btn-pass').classList.remove('hidden');
        document.getElementById('btn-decline').classList.add('hidden');
        document.getElementById('decision-msg').innerText = "1 Minuto: Responder ou Repassar?";
        
        // Timer inicia automático na fase difícil também
        this.startTimer(300);
    }

    handleDecision(action) {
        this.stopTimer();
        if (action === 'play') {
            document.getElementById('hard-mode-controls').classList.add('hidden');
            document.getElementById('btn-reveal').classList.remove('hidden');
            this.startTimer(300); // Reseta para responder
        } else if (action === 'pass') {
            const newOwner = this.currentQ.currentOwner === 'A' ? 'B' : 'A';
            this.currentQ.currentOwner = newOwner;
            this.highlightTeam(newOwner);
            document.getElementById('decision-msg').innerText = `REPASSADA para Equipe ${newOwner}!`;
            document.querySelector('.btn-pass').classList.add('hidden');
            document.getElementById('btn-decline').classList.remove('hidden');
            this.startTimer(300);
        } else if (action === 'decline') {
            document.getElementById('hard-mode-controls').classList.add('hidden');
            document.getElementById('answer-box').classList.remove('hidden');
            document.getElementById('answer-text').innerText = this.currentQ.answer;
            document.getElementById('validation-btns').classList.add('hidden'); 
        }
    }

    revealAnswer() {
        this.stopTimer();
        document.getElementById('answer-box').classList.remove('hidden');
        document.getElementById('answer-text').innerText = this.currentQ.answer;
        document.getElementById('validation-btns').classList.remove('hidden');
        document.getElementById('btn-reveal').classList.add('hidden');
    }

        resolveQuestion(isCorrect) {
        const phase = this.history[this.currentStep].phase;
        
        //Verifica se há uma equipe dona da resposta
        if (this.currentQ.currentOwner) {
            
            if (isCorrect) {
                //--- LÓGICA DE ACERTO ---
                let points = 0;
                if (phase === 1) points = 2;      //Fácil: Ganha 2
                else if (phase === 2) points = 4; //Média: Ganha 4
                else if (phase === 3) points = 8; //Difícil: Ganha 8
                
                this.scores[this.currentQ.currentOwner] += points;
                document.body.style.backgroundColor = "#064e3b"; //Verde
            } else {
                //--- LÓGICA DE ERRO ---
                let penalty = 0;
                if (phase === 1) penalty = 0;      //Fácil: Perde 0
                else if (phase === 2) penalty = 2; //Média: Perde 2
                else if (phase === 3) penalty = 4; //Difícil: Perde 4
                
                this.scores[this.currentQ.currentOwner] -= penalty;
                document.body.style.backgroundColor = "#7f1d1d"; //Vermelho
            }

            this.updateScoreboard();
        }
        
        //Avança automaticamente após 1.5 segundos
        setTimeout(() => {
            document.body.style.backgroundColor = "";
            this.nextStep(); 
        }, 1500);
    }


    manualScore(team, amount) {
        this.scores[team] += amount;
        this.updateScoreboard();
    }

    finishMatch() {
        app.goToScreen('result-screen');
        const winner = (this.scores.A >= this.scores.B) ? this.teamA : this.teamB;
        const loser = (winner === this.teamA) ? this.teamB : this.teamA;
        
        winner.score += this.scores[winner === this.teamA ? 'A' : 'B'];
        tournament.recordLoss(loser, this.scores[loser === this.teamA ? 'A' : 'B']);

        document.getElementById('winner-name').innerText = `Vencedor: ${winner.name}`;
        document.getElementById('final-score').innerText = `${this.teamA.name}: ${this.scores.A}  x  ${this.teamB.name}: ${this.scores.B}`;
    }

    getUniqueQuestion(diff) {
        const available = questionsData.filter(q => q.difficulty === diff && !tournament.usedQuestionIds.has(q.id));
        if (!available.length) { alert("Fim das perguntas!"); return null; }
        const q = available[Math.floor(Math.random() * available.length)];
        tournament.usedQuestionIds.add(q.id);
        return q;
    }

    highlightTeam(teamId) {
        this.clearHighlights();
        document.getElementById(`card-${teamId.toLowerCase()}`).classList.add(`active-${teamId.toLowerCase()}`);
    }

    clearHighlights() {
        document.getElementById('card-a').classList.remove('active-a');
        document.getElementById('card-b').classList.remove('active-b');
    }

    resetUI() {
        document.getElementById('team-selector').classList.add('hidden');
        document.getElementById('hard-mode-controls').classList.add('hidden');
        document.getElementById('answer-box').classList.add('hidden');
        document.getElementById('btn-reveal').classList.add('hidden');
        document.getElementById('q-header').innerText = "...";
    }

    updateScoreboard() {
        document.getElementById('score-a').innerText = this.scores.A;
        document.getElementById('score-b').innerText = this.scores.B;
    }

    startTimer(sec) {
        this.timerValue = sec;
        this.isTimerRunning = true;
        this.updateTimerDisplay();
        
        // Limpa intervalo anterior se existir
        if (this.timerInterval) clearInterval(this.timerInterval);
        
        this.timerInterval = setInterval(() => {
            if (this.timerValue > 0) {
                this.timerValue--;
                this.updateTimerDisplay();
            } else {
                this.stopTimer();
                // Opcional: Tocar som de fim de tempo
            }
        }, 1000);
    }

    stopTimer() { 
        clearInterval(this.timerInterval); 
        this.isTimerRunning = false;
    }
    
    toggleTimer() { 
        if(this.isTimerRunning) this.stopTimer();
        else this.startTimer(this.timerValue);
    }

    updateTimerDisplay() {
        const m = Math.floor(this.timerValue / 60);
        const s = this.timerValue % 60;
        const t = document.getElementById('timer');
        t.innerText = `${m.toString().padStart(2,'0')}:${s.toString().padStart(2,'0')}`;
        t.style.color = this.timerValue < 10 ? '#ef4444' : '#facc15';
    }
}

const tournament = new TournamentManager();
const battle = new BattleManager();
function handleEnter(e) { if(e.key === 'Enter') tournament.addTeam(); }
