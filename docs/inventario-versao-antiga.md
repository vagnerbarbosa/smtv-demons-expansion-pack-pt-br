# Versão antiga do Demon Expansion (pak 1,15 GB, 2025-03-09) vs Sp014 vs vanilla

Dados: extração em a extração do pak do mod (antiga);
Sp014 = tabelas já extraídas/traduzidas; vanilla = pt oficial.
Método: parse das tabelas de texto (hash+texto), buraco = texto real no mod e
NOT USED/ausente no pt oficial; EncountData/NKMBaseTable parseados (TBCR).

## 1. Demônios novos

| | Vanilla pt | Antiga | Sp014 |
|---|---|---|---|
| Nomes reais (CharacterName/1290) | 495 | 629 | 785 |
| Demônios novos vs vanilla | — | **134 slots (131 nomes únicos)** | 290 slots (286 únicos) |
| Perfis reais (DevilProfile/1201) | 314 | 448 (134 novos) | 607 (293 novos) |

A antiga já tem **134 demônios novos** — quase metade do total da Sp014.
A Sp014 adicionou depois **156 slots** (bloco 958–1134: Pendragon…Kaiming Shou,
incl. Holawaka 1046 e Daphne 1052) e nenhum demônio da antiga foi removido
(old-only-not-sp = 0 em todas as tabelas).

Exemplos dos 134 da antiga: Ardha, Mahakala, Helel, Raidou Kuzunoha, Dante,
Bayonetta, Krishna, Cthulhu, Izanami, Guan Yu, Alice A, Tao, Yoko, Wonder,
Ren Amamiya, Yu Narukami, Makoto Yuki, Nyx, Indra, Marici, Tiamat, Shiva,
Vishnu, Metatron, Elizabeth, Margaret, Chaos Hero, The Hero, Heroine.
14 são variantes " A"; duplicatas: Shiva ×2, Pixie A ×2, Angel ×2.
Faixas de índice: espalhados em 0–957 (+1197–1200), ou seja, reaproveitam
slots NOT USED do vanilla — não são um bloco anexado como o 958+ da Sp014.

NKMBaseTable antiga: 125 dos 134 têm registro real (campo1 = próprio ID);
129 com byte24=1. Só Pixie A (1197) e Angel (1200) são dummy de verdade.

## 2. Skills

| | Vanilla pt | Antiga | Sp014 |
|---|---|---|---|
| SkillName entradas | 950 | 950 | 2.000 |
| Nomes reais | 765 | 910 | 1.203 |
| Skills novas vs vanilla | — | **145** (dentro das 950) | 438 |
| SkillHelpMess novas | — | 155 descrições | 371 |

A antiga já tem 145 skills novas dentro da tabela vanilla (Morning Star,
Mantra, Niflheim, Armageddon, Showtime, Cadenza, passivas "Survivor",
"Avatar" elementais, únicas de Dante/Raidou etc.).
A Sp014 adicionou 17 nomes a mais dentro das 950 e **1.050 entradas anexadas**
(950–1999, das quais 276 nomes reais) — essa expansão inteira não existe na antiga.

## 3. Encontros

A antiga **já altera encontros vanilla** com demônios novos:
- **26 demônios novos como símbolo no mapa** (89 símbolos ativos), áreas
  0, 35, 36, 38, 60–64: Sati, Vairocana, Seraph (8), Mahamayuri, Kalki,
  Botis, Black Maria, Vivian, Aniel, Ganga, Hel, Kartikeya, Bai Suzhen,
  Virtue, Alraune (7), Hachiman (9), Tam Lin, Nidhoggr (7), Qitian Dasheng,
  Harpy, Lailah, Dantalion, Nyx, Peri, Medusa (5), Angel.
- **32 demônios novos em parties de batalha** (incl. Indrajit, Gemori, Rama,
  Kama, Vohu Manah, Ravana, Garuda A, Quetzalcoatl A só em party).
- Na área 61 (a da Holawaka/Daphne na Sp014), a antiga mantém Mokoi/Bicorn
  vanilla — o lote quebrado 958+ ainda não existia.

Funcionam? **Provavelmente sim, mas nunca confirmamos em jogo** — nem na
antiga nem o lote antigo dentro da Sp014 (nenhum demônio novo foi confirmado
em batalha até hoje; só perfil no compêndio). A favor: é uma versão pública
de mar/2025, os registros são completos (NKM real, símbolo, party) e o
padrão é o mesmo que a Sp014 manteve para esses 26 (símbolos quase idênticos
entre versões). Contra: o mecanismo que quebra Holawaka/Daphne nunca foi
identificado; se ele valer para qualquer demônio mod-only, os 26 da antiga
quebram igual. Só teste em jogo decide (ex.: Medusa/Alraune/Hachiman em batalha).

Na Sp014 há 33 demônios do bloco 958+ como símbolo ativo — é esse lote
(Holawaka, Daphne, Stolas, Hannya…) que está confirmado quebrado.

## 4. O resto do conteúdo da antiga

- **Raças novas: 6 das 7** — Godly, Tenma, Onmyo, Summoner, Famed, Witch
  (só Reaper é da Sp014). DevilRace antiga tem 53 entradas.
- **Itens/essências: 8 essências novas** — Dante, Vishnu, Tiamat (×2),
  Susano-o, Lucifer, Satan, Helel. Atenção: nos mesmos índices 414/416/615
  a Sp014 trocou para Huangdi/Albion/Pangu; Sudarshana/Sahasrara/Trishula
  (114–116) não existem na antiga.
- **LoadingMess: só 7 textos novos** (vs 45 na Sp014).
- **Chain Effects: 0 perfis com "Chain Effect:"** na antiga (54 na Sp014) —
  a mecânica de efeitos em cadeia é posterior.
- **GardenSpeech: as 13 tabelas já existem** na antiga.
- **Modelos/atores**: Design\Character\Devil + Blueprints\Character\Devil
  com DevNNN dos demônios novos da época (ex. Dev154 Dante, Dev170/176/177/
  184–187/196/199); pak de 1,15 GB vs 3,22 GB da Sp014.
- **Fusão**: UniteCombineTable presente (6,3 MB); SkillData, ItemTable,
  EncountData/EventEncountData presentes com o mesmo tamanho estrutural da Sp014.
- Tabelas en: 22 (vs 37 na Sp014); sem ItemHelpMess, sem tabelas de
  missão/navi/tutorial novas.

## 5. Balanço: antiga como base + nossa tradução v8

**Ganha:** 134 demônios novos, 145 skills novas, 6 raças, 8 essências e
encontros novos em 9 áreas — sem o lote 958+ confirmado quebrado
(Holawaka/Daphne e vizinhos simplesmente não existem; área 61 volta ao vanilla).

**Perde vs Sp014:** 156 demônios (bloco 958–1134 inteiro: Flynn, Nanashi,
Gabriel/Michael/Uriel/Raphael, Sekhmet, Ares, Sobek…), 293 nomes de skill
(17 nas 950 + 276 anexados) e 216 descrições, Chain Effects (54 perfis),
raça Reaper, 3 itens, 38 textos de loading, modelos/efeitos novos do pak maior.

**Tradução v8 sobre a antiga:**
- Aplica direto (mesmos índices): CharacterName, DevilProfile, SkillName
  0–949, SkillHelpMess 0–949, DevilRace (Reaper extra inofensiva),
  LoadingMess, GardenSpeech. Textos de demônios/skills ausentes ficam
  inertes nos slots — não aparecem porque o conteúdo não existe.
- Precisa recorte/correção: **ItemName** — essências 414/416/615 têm dono
  diferente na antiga (Dante/Tiamat/Helel, não Huangdi/Albion/Pangu) e
  114–116 não existem; ItemHelpMess da v8 descreve itens ausentes (inofensiva,
  mas desnecessária). SkillName/SkillHelpMess 950–1999 da v8 são entradas
  anexadas sem SkillData correspondente na antiga — provavelmente inertes,
  mas o recorte limpo é gerar a variante só com 0–949.

**Veredito honesto:** a antiga é um mod substancial por si só — não é
"vanilla com meia dúzia de demônios". Se os encontros novos dela funcionarem
em jogo, ela é uma base jogável e estável com nossa tradução, ao custo de
abrir mão do conteúdo 958+. Se quebrarem igual, trocar de versão não resolve
nada e a Sp014 continua melhor pelo conteúdo. O teste que decide é barato:
rodar a antiga (com ou sem tradução) e olhar um demônio novo em batalha —
Medusa, Alraune ou Hachiman.
