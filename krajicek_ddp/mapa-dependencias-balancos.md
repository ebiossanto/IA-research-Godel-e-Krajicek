# Mapa de dependências e balanços — dossiê Gödel–Krajíček (passo 2)

**Data:** 30/12/2026 · **Fontes:** INDICE v6.84, README (11/12/2026), `c-coord-amb-9-11.md`,
`c-coord-q-w.md`, `c-coord-fixar-d.md`, `c-coord-q-reach.md`, `c-coord-abertos.md` (leitura de texto).
**Classificação:** (P) próprio · (A) fonte/autor · (C) conjectura/aberto. Nenhum veredito novo é criado aqui;
este documento só desenha dependências já registradas.

## 0. Registro da decisão (passo 1)

Em **30/12/2026, Euzébio aprovou os passos 1 e 2** do documento de atualização
(`gk-atualizacao-licoes-openai-riemann.md`). A decisão de conteúdo das ambiguidades segue,
**salvo correção dele na leitura**, a recomendação da folha de decisão:
**Amb. 9 = convenção operativa** (`[τ_N]=1 ⟺ W_N≠∅`, nível de B(p); leitura literal vira (Q-τ-lit))
e **Amb. 11 = (K3) + reformulação** ((Q-aut) aberta por modelo, hipótese explícita na rota H1).
**Ponto a confirmar por ele:** se aprova esse conteúdo específico, e não só os passos.
Nenhum commit foi feito; as edições editoriais (H1 §1.1, enunciados da rota H1, INDICE)
aguardam aprovação do texto exato.

## 1. Mapa de dependências (uma página)

Hipóteses nomeadas: **H-Op** convenção operativa Amb. 9 · **H-Q1** q total / semântica de τ_N (Q1 aberta) ·
**H-Aut** (Q-aut) SIM · **H-Fin** (∗′_fin) · **H-Rα/H-Rβ** rotas de extração/compressão ·
**H-R1*** escopo R1* (nomes padrão, guarda R(N)⊆m).

| Veredito | Estatuto | Depende de | Se a hipótese cair |
|---|---|---|---|
| Q-compactness SIM | (P) | H-Op | sem H-Op (leitura literal): reverte a aberto (C), passa a depender de (Q-τ-lit) |
| no-G (Thm 1.1, via Q-equiv) | (P) | H-Op | idem: reverte a aberto; Q-equiv em si permanece como equivalência |
| (B) refutada | (P) | H-Op | reverte a aberto sob leitura literal |
| M.4 refutada | (P) | H-Op | sob literal, M.4 teria razão; refutação cai |
| Teorema K (coleção interna impossível; T_PV+BB+(S2)(S3)(S4) inconsistente) | (P) | **incondicional** no escopo declarado (axiomas S2–S4) | — |
| T_PV+(S4) ⊢ ∀r φ(r); ¬φ internamente insatisfatível (L1) | (P), condicional a T1∧T2 herdados do passo (5) | T1 (i₀∈M*, r1 aberta (C)) e T2 ("hence by (8)", justificativa (C)) | sem T1∧T2: volta a condicional não promovível; dicotomia L.1′ idem |
| M.2: C_{N_s}≡⊥ | (P) firme sob H-R1*; **condicional** fora dele | H-R1* + H-Q1 (alcance merge/não-padrão) | q parcial com merge: M.2 pode falhar; 2ª fonte de não-compactude não fecha |
| Dicotomia N / (C1′) | (C) aberta | H-Aut, H-Fin, H-Rα, H-Rβ (travamentos independentes) | cada travamento resolvido sozinho não decide (C1′); rota D provou que nem condicional a (C-coord) ela se decide (P) |
| DD_Res ∈ P, refutação pura ≤\|π\| | (P), auditoria externa 1ª via sustenta c/ 2 correções; 2ª via pendente | definições do recorte/DAG/pureza (checklist §A) | se o recorte não for fiel ao DD_P: resultado vale para o objeto formalizado, não para o alegado |
| F1: passo (5) de [K19] | **reclassificado**: lacuna refutada 29/11; passo VÁLIDO (i) com ressalvas r1–r3 (C) | estrutura L_PV ⟹ Log(M*)⊆M* (A, autor 12/10) | ressalvas r1–r3 abertas mantêm T1/T2 condicionais (ver L1) |
| (Q-reach) SIM | (P) | **incondicional** (nome-identidade N_id) | — |
| K-equiv exato: (K1)⟺¬(Q-aut) | (P) | (Q-reach) | — (herda incondicionalidade) |
| Não-decisão Amb. 11 (axiomas não determinam D em índices novos) | (P) | **incondicional** dados (S1)–(S4) e D fixado | só cai se D ou os axiomas mudarem — aí é outro dossiê |
| E1: ¬(C-coord)^tot sob R1 | (P) incondicional no escopo R1 | H-R1 (não R1*) | fora do escopo R1: (C-coord) segue sem decisão nas rotas (B)/(E) |

**Leitura do mapa:** três vereditos são incondicionais (K, Q-reach/K-equiv, não-decisão);
quatro dependem de uma única decisão editorial (H-Op) e fecham com o passo 1;
o resto trava em Q1, T1/T2 ou nos três travamentos independentes de (C1′).
A cascata é rasa — diferente da OpenAI, nenhum veredito firme repousa sobre três camadas (C).

**Divergências com o INDICE/README apontadas:**
1. README (11/12) ainda lista "lacuna verbatim F1" como resultado principal nº 1; o INDICE
   (v6.50, 29/11) registra a reclassificação: a lacuna não existe. README desatualizado nesse ponto.
2. README diz M.2 "CONDICIONAL sob q total" sem o refinamento R1* (firme no escopo R1*,
   v6.62) — o INDICE é a fonte vigente.
3. INDICE v6.72 diz "(Q-aut) como único travamento" de N.2/N.3; v6.74–6.76 acrescentam
   (∗′_fin) e R-β como travamentos independentes. A frase de v6.72 está superada.

## 2. Balanços de custo

### 2.1 (Q-τ-lit): balanço real, com cruzamento fora do alcance ingênuo

Variáveis: t = parâmetro de tamanho do nome N_s (nº de bits/índices em jogo);
big-OR = disjunção literal sobre todos os q, com ~2^t disjuntos;
S = tamanho da menor prova EF em M₀ de ¬(big-OR); M₀ contém apenas objetos
internamente finitos cujos tamanhos são elementos de M₀ (possivelmente não-padrão).

- **Termo que cresce:** a prova ingênua custa S ~ 2^t (enumerar disjuntos).
  Pior: se 2^t ∉ M₀, a própria disjunção literal pode não existir em M₀ —
  aí não há enunciado interno a provar, e o balanço nem começa.
- **Termo que limita:** o que M₀ contém como prova: só conta S ∈ M₀ com
  verificação EF interna. Não há cota superior conhecida para S nem prova
  simbólica/uniforme exibida que dispense a enumeração.
- **Onde cruzam:** cruzariam se existisse prova de tamanho polinomial em t
  (uniforme) dentro de M₀. Nenhuma exibida, nenhuma obstrução provada.
**Veredito:** balanço genuíno (crescimento exponencial contra orçamento interno),
mas o cruzamento é **questão aberta (C)**, não impossibilidade: falta ou a prova
uniforme ou um lower bound. É o análogo exato de um balanço de complexidade sem
o termo de erro controlado — por isso a decisão H-Op contorna, não resolve.

### 2.2 N.2/N.3: travamento conceitual, não de custo

Variáveis: α = código da lista, m = len(α); i = índice novo (i<m, i∉M₀);
(Q-aut) = existe i novo com D(α,i) tautológico (sem falsificador em M₀).

Aqui não há termo que cresce contra termo que limita: pelo teorema de não-decisão,
os axiomas são compatíveis com (Q-aut) SIM e com NÃO — é indeterminação de conteúdo
de α, não orçamento. Os sub-travamentos confirmam: (∗′_fin) é escolha de falsificadores
com fecho PV evitando D (existência, não tamanho); R-β decompõe-se em simulação,
fechamento e tamanho, e só o terceiro é custo — e ele colapsa no candidato X, cuja
obstrução exata é a prova literal ¬τ_{N_s} ~2^t, ou seja, recai em (Q-τ-lit).
**Veredito:** N.2/N.3 trava por **conceito** (fato sobre α não determinado + escolhas
de existência), com um único fio de custo que desemboca no balanço 2.1. Escrever
N.2/N.3 como balanço seria maquiagem; o registro honesto é este.

## 3. Fechamento

Critério cumprido: todo veredito citado tem hipótese nomeada ou marca de incondicional;
nenhum veredito novo; três divergências README/INDICE apontadas acima para correção
editorial futura, com aprovação de texto exato antes de qualquer commit.
