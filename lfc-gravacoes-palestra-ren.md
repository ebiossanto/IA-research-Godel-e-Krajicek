# A4/A5 — Gravações LFC (INI Cambridge) e a palestra do Ren

**Data da verificação:** 19/12/2026 (rodada inicial) · 20/12/2026 (referee
hostile — ver seção própria ao final). **Fontes:** páginas oficiais do Isaac
Newton Institute (newton.ac.uk), talks.cam.ac.uk, página/CV de Hanlin Ren,
ORA-Oxford, YouTube (canais do INI) e abstracts oficiais dos seminários.
Nada foi baixado; nenhum contato feito.
**Contexto:** itens A4 e A5 da varredura de 27/11/2026
(`varredura_web/VARREDURA_WEB_2026-11-27.md`, caminho no repositório).

> **Estado geral:** o programa LFC já encerrou (seminários até meados de
> dezembro/2026) e o INI **gravou e publicou** as sessões: cada seminário tem
> página oficial em `newton.ac.uk/seminar/<id>` com o vídeo embutido do canal
> do INI no YouTube (canais por sala: Seminar Room 1 / Seminar Room 2, além do
> canal principal @isaacnewtoninstitute). Ou seja: A4 não é mais "monitorar",
> é **assistir ao arquivo**. Páginas-índice oficiais:
> - Programa LFC: https://www.newton.ac.uk/event/lfc/
> - Workshop LFCW02 (19–23/10/2026): https://www.newton.ac.uk/event/lfcw02/
> - Workshop LFCW03 (30/11–04/12/2026): https://www.newton.ac.uk/event/lfcw03/

---

## A4 — Gravações relevantes para o dossiê

### Prioridade máxima (eixos diretos do dossiê)

| Data | Palestrante | Título | Gravação / página oficial | Por que importa |
|---|---|---|---|---|
| 01/10/2026 | **Pavel Pudlák** | Rothschild Public Lecture — *Complexity of computations and proofs* | https://www.newton.ac.uk/seminar/50770 (vídeo embutido) | Pudlák é a fonte candidata do Q2.4 (§6–§7). No abstract oficial ele apresenta a conjectura inspirada em Gödel: enunciados de consistência não teriam provas polinomiais em sistemas fortes — implicaria P≠NP e "a hierarquia de sistemas de prova não tem topo". É a versão pública e atual do pensamento dele. |
| 29/10/2026 | **Jan Krajíček** | *Facets of the logical foundations of complexity theory* | https://www.newton.ac.uk/seminar/51488 · gravação: https://youtu.be/phE8Qf-4pFQ (**~99 min**, 5934 s; upload 30/10; verificado 20/12) | O próprio Krajíček, organizador do programa, expondo o "triângulo" teorias–sistemas de prova–classes e três perguntas informais: consistência de hipóteses com aritméticas fracas, significado de "plausível", e se importa em que teoria se prova a correção de um algoritmo **(C: resumo de conteúdo não publicado em fonte oficial — a página do seminário não tem abstract; confirmar ao assistir)**. Leitura direta do estado mental atual do autor do dossiê. |
| 24/11/2026 | **Hanlin Ren** | *The complexity of Range Avoidance (and why you should care)* | https://youtu.be/2xT_HXuyeIQ · registro: https://talks.cam.ac.uk/talk/index/274172/ | Ver seção A5 abaixo. |
| 22/10/2026 (LFCW02) | **Hanlin Ren** | *Many proof complexity generators inside one demi-bits generator* | https://www.youtube.com/watch?v=WnF_oDpfJEM · https://www.newton.ac.uk/seminar/51883/ | A ponte explícita range avoidance ↔ **geradores de complexidade de provas** (frente D do dossiê). Complementa a palestra de 24/11 pelo lado da dureza. |
| 08/10/2026 | Tianqi Yang | *Does a Range Avoidance Oracle Help Solve Decision Problems?* | Grade do programa (Room 2) | Par da palestra do Ren: o que um oráculo de range avoidance compraria para problemas de decisão. |
| 22/10/2026 (LFCW02) | Michal Garlík | *Lower Bounds for the Weak Rank Principle* | https://www.newton.ac.uk/seminar/51884/ | Trabalho conjunto **Garlík–Gryaznov–Ren–Tzameret**: *The Weak Rank Principle: Lower Bounds and Applications* (ECCC TR26-133, 07/08/2026; STOC 2026, DOI 10.1145/3798129.3800735). Generalização algébrica da FDP fraca (WPHP) que admite lower bounds de complexidade de provas em regimes onde não os há para WPHP. Garlík já é referência do corpus (FDP para k-DNF resolution). **Não confundir** com *Weak Rank Problems for Boolean Matrices* (Ren–Y. Wang–Z. Wang, STOC 2025) — obra distinta. |
| 23/11/2026 | Gaia Careinini | *ETH is False* | Registro: https://talks.cam.ac.uk/talk/index/274325/ (Room 2, 14:00–16:00; **sem abstract publicado** no talks.cam) | Sessão de escrutínio dos claims de outubro/2026 de refutação da ETH: preprint OpenAI *The Exponential Time Hypothesis is False* (17/10, rev. 25/10/2026; autor único "OpenAI"; algoritmo determinístico que conta #k-CNF em tempo 2^(n/(log n)^(1/2+o(1))) com espaço polinomial, teorema formalizado em Lean) + claim independente da Anthropic. **Caveat verificado (A): a existência e o estado do claim são fato; a verdade do resultado é (C)** — sem peer review; grupo de escrutínio liderado por Impagliazzo–Paturi–Williams (os proponentes da ETH) examina a prova e declarou publicamente que participação não é certificação. Relevante porque ETH/geradores/lower bounds se tocam no dossiê. |
| 09/11/2026 | Ján Pich | *Unprovability of circuit lower bounds* | https://newton.ac.uk/seminar/51794 | Abstract oficial: S^2_2(α) não prova lower bounds superpolinomiais de circuitos a menos que geradores pseudoaleatórios criptográficos não existam. Pich é nome central do eixo unprovability do dossiê. |
| 21/10/2026 (LFCW02) | Ján Pich | *Efficient adversaries* | https://www.newton.ac.uk/seminar/51885 | Caracterização do tamanho de provas de Frege por jogos prover–adversary de **Pudlák e Buss**. |
| 28/09 e 05/10/2026 | Dimitrios Tsintsilidas | *Witnessing theorems for unprovability of circuit upper bounds* (+ continuação) | https://www.newton.ac.uk/seminar/51779 (vídeo embutido) | Reading group de unprovability; lista de leitura oficial cita Krajíček–Pudlák–Takeuti, Cook–Krajíček e Krajíček–Oliveira — o cânone do eixo. |
| 19–23/10/2026 (LFCW02) | Ondřej Ježil | *Ultrapowers, Boolean Valued Models and Forcing in Bounded Arithmetic* | Grade do LFCW02: https://www.newton.ac.uk/event/lfcw02/ | **Forcing em aritmética limitada** — o eixo forcing do dossiê em forma de palestra de workshop. |
| set–dez/2026 | Gabriel Krejčí / Ondřej Ježil | *Forcing Reading Group* (sessões semanais, terças, Room 2) | Grade do programa: https://www.newton.ac.uk/event/lfc/ | Série recorrente; gravações, quando publicadas, ficam nas páginas de seminário/canal Room 2. **Estado:** sessões constam da grade oficial; não confirmei gravação individual de cada sessão — acompanhar pela página do programa. |
| 26/10–14/12/2026 | Albert Atserias | *Recent Progress on Unprovability of Complexity Bounds* (reading group, quinzenal) | Grade do programa | O fio condutor do eixo unprovability durante todo o programa. |
| 20/10/2026 (LFCW02) | Emil Jeřábek | *Cauchy integral theorem in a TC⁰ arithmetic* | https://www.newton.ac.uk/seminar/51895/ | Jeřábek é referência do corpus; formalização em aritmética fraca (TC⁰). |
| 08/12/2026 | Meena Mahajan | Kirk Public Lecture — *Games, strategies, and the complexity of proofs* | Grade do programa (Room 1) | Palestra pública de fechamento; boa visão panorâmica. |

### LFCW03 — *Bridges between proofs, communication, and computation* (30/11–04/12/2026)

Workshop já realizado, com gravações publicadas nas páginas oficiais de cada
seminário (Room 1). Grade completa: https://www.newton.ac.uk/event/lfcw03/
Destaques verificados com vídeo:

- 30/11 — Dmitry Itsykson, *Strong ETH holds for bounded-depth resolution over
  parities*: https://newton.ac.uk/seminar/52311 (contraponto direto ao
  "ETH is False": ETH forte **vale** para resolução de profundidade limitada
  sobre paridades).
- 30/11 — Yaroslav Alekseev, *Towards AC⁰[2] Frege I*:
  https://newton.ac.uk/seminar/52333 · Svyatoslav Gryaznov, *Towards AC⁰[2]
  Frege II*: https://newton.ac.uk/seminar/52312 (lower bounds para
  AC⁰[2]-Frege, problema central aberto; inclui prova simplificada de Braun
  2026 e a menção a lower bound exponencial para resolução sobre paridades
  com prova assistida por IA).
- 30/11 — Kilian Risse, *Superpolynomial length lower bounds for tree-like
  semantic proof systems*: https://newton.ac.uk/seminar/52313
- 01/12 — Srikanth Srinivasan, *Monotone vs. non-monotone in algebraic
  complexity*: https://newton.ac.uk/seminar/52319
- 02/12 — Jakob Nordström, *On the Power of Polynomial Calculus over
  Non-Boolean Domains*: https://newton.ac.uk/seminar/52323
- 03/12 — Mika Göös, *Some open problems to prompt*:
  https://www.youtube.com/watch?v=PBDqgSnS6PY (problemas abertos de
  comunicação/query; título brinca com prompting de IA)
- 03/12 — Susanna de Rezende, *Lifting and recent developments (survey)*;
  Edward Hirsch, *New results on Karp-Lipton collapse classes*:
  https://newton.ac.uk/seminar/52328
- 04/12 — Noah Fleming, *TFNP in the Random Oracle Model*; Meena Mahajan,
  *Subgame-perfect strategies and QBF proofs*:
  https://newton.ac.uk/seminar/52324 · Benedikt Pago, *Symmetric Proofs in
  the Ideal Proof System* (com PDF de slides na página):
  https://newton.ac.uk/seminar/52322

**Nota de estado:** nem toda sessão da grade tem página de seminário indexada
nos buscadores ainda; o caminho confiável é a grade oficial do evento, que
linka cada seminário, e os canais de sala do INI no YouTube. Reading groups
(forcing, filosofia, unprovability) são sessões de trabalho — publicação de
gravação é menos garantida que a das palestras de workshop.

---

## A5 — A palestra do Ren: *The complexity of Range Avoidance (and why you should care)*

**Identificação (fato verificado):**
- Palestrante: **Hanlin Ren** (Institute for Advanced Study, Princeton;
  também Max-Planck-Institut für Informatik, Saarbrücken).
- Título exato: *The complexity of Range Avoidance (and why you should care)*.
- Data: **24/11/2026, 14:00–16:00**, Seminar Room 2 do INI, dentro do
  programa LFC. Registro: https://talks.cam.ac.uk/talk/index/274172/
- Gravação: https://youtu.be/2xT_HXuyeIQ (**~102 min**, 6151 s, com
  perguntas; duração verificada no YouTube em 20/12). Link confirmado na
  página/CV do próprio Ren.
- Slides: não localizei PDF oficial da palestra; o material escrito de apoio
  é a tese dele **(A) confirmado:** Ren, H. (2025), *The Complexity of
  Explicit Construction Problems*, PhD thesis, University of Oxford —
  https://ora.ox.ac.uk/objects/uuid:d969ff0d-8a9f-49b4-b3c9-c663ef1cda87
  — e o paper Ren–Santhanam–Wang, FOCS 2022.

### O que é range avoidance, em linguagem simples

Dado um circuito que recebe *n* bits e devolve **mais** bits do que recebe
(saída mais longa que a entrada), a imagem do circuito cobre só uma fração
pequena de todas as strings possíveis de saída. O problema **Avoid** pede:
*exiba uma string que o circuito nunca produz*. Existência é trivial
(contagem/pigeonhole — é o princípio dual fraco da casa dos pombos, dwPHP);
uma string aleatória quase certamente serve. A dificuldade é **construir**
essa string deterministicamente, de forma eficiente e provada. Verificar um
candidato parece exigir oráculo NP ("existe entrada que gera isto?" é NP).

### O que a palestra mostra (síntese do conteúdo)

> **(A)-nc:** reconstrução a partir da literatura publicada de Ren e
> colaboradores (FOCS 2022, STOC 2023, ITCS 2026) e da grade do LFC — o
> talks.cam **não publica abstract** desta palestra e o vídeo não foi
> assistido. Nenhum ponto abaixo depende de conteúdo exclusivo da palestra.

1. **Limites triviais:** aleatoriedade resolve fácil; com oráculo NP há
   algoritmo randomizado sem erro. A pergunta é o determinístico.
2. **Se Avoid estivesse em FP** (determinístico polinomial), cairiam de uma
   vez construções explícitas clássicas: **matrizes rígidas** determinísticas
   e **tabelas-verdade duras** — essencialmente os melhores lower bounds de
   circuitos que o método probabilístico promete. Cada família de construção
   explícita se reduz a range avoidance num regime de parâmetros.
3. **Caso NC⁰** (circuitos muito restritos): mesmo o regime de stretch mais
   apertado segue misterioso, com ligações a refutar k-SAT aleatório,
   primitivas criptográficas em NC⁰ e lower bounds cell-probe.
4. **O alvo natural é FP^NP, não FP:** três razões — dinamização do algoritmo
   existente, o **método algorítmico de Ryan Williams** (algoritmos de análise
   de circuitos viram lower bounds / resolvem Avoid) e a noção de **Korten**
   da construção explícita mais dura (FOCS 2021, *The Hardest Explicit
   Construction*; **referee 20/12:** o texto trazia "Cottom" — nome
   inexistente na literatura; erro por Korten, corrigido). Resultado
   incondicional relatado: Avoid
   para ACC⁰ está em FP^NP em parâmetros adequados, com ingrediente novo
   (PCPs retangulares).
5. **Lado da dureza (trabalho do Ren e colaboradores):** sob a conjectura dos
   **demi-bits** de Rudich, Avoid ∉ SearchNP (não tem algoritmo NP de
   busca) — e isso se traduz
   em **geradores de complexidade de provas** que nenhum sistema de prova
   (não-uniforme) quebra. Formulação clássica (FOCS 2022): *Avoid ∈ FNP se e
   somente se existe sistema de prova proposicional que quebra todo gerador
   de complexidade de provas não-uniforme.*

### Ligação com o dossiê Gödel–Krajíček

- **Geradores (frente D):** um gerador de complexidade de provas é, em
  essência, um circuito esticador cuja imagem é "dura de provar que evita";
  range avoidance é a pergunta complementar (achar o ponto fora da imagem).
  A palestra do Ren e a do LFCW02 (*Many proof complexity generators inside
  one demi-bits generator*) são a literatura viva exatamente desse eixo.
- **Krajíček:** o paper novo dele sobre a falha da FDP forte (arXiv:2604.04830,
  já registrado na varredura) combina **Ilango (2025)** [ECCC TR25-190] +
  **Ren et al. (ECCC TR25-191, 2025; ITCS 2026)** + gadget generator
  (Krajíček, *A proof complexity generator*, ICLMPS Beijing 2007, pub. 2009).
  Ou seja: Ren é coautor da maquinaria que
  o Krajíček está usando agora — assistir ao Ren é ler a fonte de um dos
  ingredientes do resultado mais recente do autor do dossiê.
- **dwPHP/totalidade:** a totalidade de Avoid é o dual weak pigeonhole
  principle — o mesmo tipo de enunciado cuja provabilidade em teorias fracas
  (PV, S¹₂ + dwPHP) estrutura o eixo unprovability do dossiê. A conjectura
  dos demi-bits **secure against AM/O(1)** implica a não-provabilidade do
  dwPHP em **PV₁** — não em PV (ITCS 2026 / ECCC TR25-191; o mesmo
  resultado separa APC₁ de PV₁). **Referee 20/12:** o texto original dizia
  "PV" sem o qualifier; corrigido.
- **Inferência (marcada como tal):** se a frente D do dossiê for reaberta, a
  dupla Ren (24/11 + 22/10) + Garlík (22/10) é o trio mínimo de atualização;
  nada aqui altera Q1 nem os vereditos atuais do dossiê — é material de
  apoio/contexto, não nova frente.

---

## Próximos passos de estudo (ordem sugerida, sem abrir frente nova)

1. **Pudlák, Rothschild Lecture (01/10)** — ~1h. Panorama público e a
   conjectura gödeliana dele na voz do autor. Melhor custo-benefício.
2. **Krajíček, *Facets…* (29/10)** — ~1h40. O mapa mental atual do autor do
   dossiê; assistir com o INDICE ao lado e anotar onde Q1/Q2 encostam.
3. **Ren, *Range Avoidance* (24/11)** — ~1h40. A5 propriamente dito.
4. **Ren, *Many proof complexity generators…* (22/10)** — ~1h. Fecha o par
   geradores/demi-bits.
5. **Itsykson, *Strong ETH holds…* (30/11) + Careinini, *ETH is False*
   (23/11)** — ~1h30 no total. O par claim/contraponto, com o caveat de
   peer review em mente.
6. **Pich, *Unprovability of circuit lower bounds* (09/11)** — ~1h30.
   O eixo unprovability em forma condensada.
7. Se sobrar fôlego: Ježil (forcing em aritmética limitada) e Alekseev/
   Gryaznov (AC⁰[2]-Frege I/II) — ~2h30.

Total do núcleo (1–6): **≈8h**, em sessões de 1–2h. Sugestão de ritmo:
uma palestra por semana, sem deslocar as frentes ativas — é arquivo, não
prazo. Acompanhar publicações restantes pela grade oficial do programa e
pelos canais de sala do INI.

---

## Rodada de referee hostile (20/12/2026)

Autocrítica sobre este próprio arquivo, com fonte verificável para cada
objeção. Taxonomia: **(A)** = fato verificado em fonte oficial primária;
**(A)-nc** = externo verificado por checker, sem peer review do conteúdo;
**(C)** = inferência/claim pendente de confirmação.

| # | Objeção do referee | Veredito e correção |
|---|---|---|
| 1 | "Cottom" (noção da construção explícita mais dura) — nome inexistente na literatura | **Erro → Korten, corrigido.** Oliver Korten, *The Hardest Explicit Construction*, FOCS 2021 (arXiv:2106.00875); a conexão range avoidance↔derandomização/lower bounds é atribuída a [Kor21] na literatura (ex.: ECCC TR25-030). **(A)** |
| 2 | Tese de Ren ("Oxford, 2025") sem título conferido | **Confirmado.** ORA-Oxford: Ren, H. (2025), *The Complexity of Explicit Construction Problems*, PhD thesis, University of Oxford. Link adicionado. **(A)** |
| 3 | "~98 min" da gravação do Krajíček | **Confirmado com ajuste.** Vídeo `phE8Qf-4pFQ` (canal INI): 5934 s = **99 min**; upload 30/10/2026; descrição confere título/data/sala. Corrigido para ~99 min. **(A)** |
| 4 | "Ilango (2025)" | **Confirmado.** ECCC TR25-190 (2025), *The Oracle Derandomization Hypothesis is False (And More) Assuming No Natural Proofs* — bib [4] de arXiv:2604.04830. **(A)** |
| 5 | dwPHP: "PV" vs PV₁ e qualifier dos demi-bits | **Corrigido.** ITCS 2026 (ECCC TR25-191): demi-bits *secure against* AM/O(1) ⇒ dwPHP não-provável em **PV₁** (separando APC₁ de PV₁), não em PV. **(A)** |
| 6 | Caminho `hidden_files/gk-push/…` do arquivo-base | **Corrigido** para o caminho real no repositório: `varredura_web/VARREDURA_WEB_2026-11-27.md`. **(A)** |
| 7 | Abstracts das palestras do Krajíček (sem. 51488) e do Ren (talks.cam 274172) | **Ambos não publicados** nas páginas oficiais. Consequências: (i) o resumo das "três perguntas" do Krajíček marcado **(C)** até assistir; (ii) a síntese da palestra do Ren marcada **(A)-nc** (reconstruída da literatura dele). **(A)** |
| 8 | Veículo de publicação do "weak rank" | **Dois papers distintos, não confundir:** (a) Garlík–Gryaznov–Ren–Tzameret, *The Weak Rank Principle: Lower Bounds and Applications* — ECCC TR26-133 (07/08/2026), **STOC 2026** (é o da palestra 51884); (b) Ren–Y. Wang–Z. Wang, *Weak Rank Problems for Boolean Matrices…* — **STOC 2025** (arXiv 2406.10052). **(A)** |
| 9 | Título da palestra do Pich em 09/11 (sem. 51794) | **Confirmado:** *Unprovability of circuit lower bounds*, J. Pich, 09/11 11:00–12:30. Abstract: S²₂(α) não prova lower bounds superpolinomiais de circuitos a menos que PRGs criptográficos não existam (feasible interpolation + natural proofs; NW-generators; pseudo-width). **(A)** |
| 10 | "ETH is False" (Careinini, 23/11) | talks.cam **sem abstract**; título/data/sala confirmados. Conteúdo atribuído ao preprint OpenAI (17/10, rev. 25/10/2026, autor único "OpenAI", formalização Lean, grupo Impagliazzo–Paturi–Williams em escrutínio aberto) + claim independente da Anthropic. **(A):** existência e estado do claim; **(C):** a verdade do resultado — segue sem peer review. |
| 11 | Título *Efficient adversaries* (sem. 51885) | **Confirmado:** J. Pich, 21/10 11:00–11:40, Room 1; abstract confere jogos prover–adversary de Pudlák–Buss. **(A)** |
| 12 | Alegações dos itens 4 e 5 da síntese (FP^NP/ACC⁰; FOCS 2022) | **Confirmadas:** primeiro FP^NP incondicional para ACC⁰-Avoid com PCP retangular curto/suave (STOC 2023, Chen–Huang–Li–Ren, ECCC TR23-072); equivalência Avoid ∈ FNP ⟺ sistema de prova quebrando geradores não-uniformes (FOCS 2022, Ren–Santhanam–Z. Wang). **(A)** |

**Escopo do referee:** este arquivo é **material de apoio (arquivo)**, não
resultado novo — nenhuma claim **(C)** foi promovida, nenhuma frente nova
foi aberta, Q1 permanece aberta por decisão do autor. Pendências: assistir
Pudlák (01/10), Krajíček (29/10), Ren (24/11 e 22/10); conferir gravações
dos reading groups (forcing, unprovability) quando publicadas.
