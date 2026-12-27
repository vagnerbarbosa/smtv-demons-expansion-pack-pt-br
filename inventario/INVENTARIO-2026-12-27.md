# Inventário de tradução restante — Demon and Skill Expansion (SMT5V)
Data: 2026-12-27. Decisão: traduzir TODOS os demons novos e skills.
Método: parse hash+FString (inventario/parse_tabela.py), mod en vs pt oficial,
buraco = texto real no mod e NOT USED/placeholder/ausente no pt, por índice.
Placeholder inclui `NOTUSED:...` sem espaço (SkillHelpMess).

## Resumo executivo
- DevilProfile: 263 perfis em inglês interino, 91.840 chars (~15.874 palavras),
  média 349 chars/perfil, 245 textos únicos. 6 lotes de ~16k chars.
- SkillName: 215 nomes anexados (950–1197) reais ainda em inglês (190 únicos)
  + 20 nomes próprios mantidos de propósito em 0–949. 26 dos 215 têm
  equivalente oficial pt exato reutilizável; 31 são "Summon: X".
- SkillHelpMess (descrições de skill): buraco real 371 entradas, 328 únicas,
  42.791 chars, média 115 chars. Tags <skill_tgt> etc. preservar.
- LoadingMess: 45 textos, 13.508 chars (lore de loading dos demons novos,
  texto irmão do DevilProfile, sem quebra de linha manual).
- DevilRace: 7 raças. ItemName: 11. ItemHelpMess: 3. GardenSpeech: 14
  entradas (13 índice 0 reaproveitáveis do índice 2 oficial + artefato 008).
- 20 tabelas com buraco zero (ver lista). NameSortIdTable: numérica, fora.

## DevilProfile
1201 entradas mod/pt; mod real 607, pt real 314, mod-only 293.
66 já traduzidos; 263 EN interino = exatamente o restante (v4 confere byte a
byte com o mod). Sem buraco extra: pt_real & mod_not = 0.
Lotes sequenciais ~16k chars (índice, n, chars):
1. 5–220, 43, 15.871 (Mahakala…Maria A)
2. 228–546, 43, 15.586 (Izanami…Vohu Manah)
3. 547–964, 44, 15.639 (Indra…Hathor A)
4. 965–1019, 50, 15.918 (Master Therion…Kinnari)
5. 1020–1068, 48, 15.683 (Taowu…Nephthys)
6. 1069–1200, 35, 13.143 (Leto…Angel)
Faixas densas: 900–999 (50 perfis), 1000–1099 (96).

## SkillName / SkillHelpMess / SkillInfoMess
SkillName: mod 2000, pt 950. Mod-only 0–949 = 162 (142 traduzidos na v4;
20 nomes próprios mantidos: Mantra, Niflheim, Ratnamaru, Rasa, Diwali,
Bhagavad Gita, Yomotsu Okami, Samildanach, Ome Acatl, Ce Acatl, Wukong,
Nirvana, Brahma Sutra, Samudra Manthan, Halahala, Avatar, Brahmastra,
Shakti, Cadenza, Showtime). Anexadas 950–1999: 276 reais (774 placeholder
SKILL_NAME_SKILL_ID_*), 61 traduzidas, 215 em inglês (190 únicas; duplicatas
Chaturbhuja x8, Authoritative Stance x7, Oneness of Body x7).
SkillHelpMess: mod 2000, pt 950; buraco real 371 (204 em 0–949, 167 em
950–1231), 328 únicas, 42.791 chars, ~6.598 palavras, média 115 chars.
21 reutilizáveis exatas da pt oficial. Tags: <skill_tgt> 240x,
<skill_elm 0> 171x, <skill_minhit> 65x, <skill_maxhit> 35x, <skill_bst N>.
SkillInfoMess: 550/550, buraco 0.

## Demais 34 tabelas do mod (buraco mod-only)
Com buraco:
- Common\LoadingMess: 45, 13.508 chars, média 300.
- Common\DevilRace: 7 (0 Godly, 1 Tenma, 9 Onmyo, 50 Summoner, 51 Famed,
  52 Witch, 53 Reaper); mod 54 vs pt 50 (4 anexadas).
- Item\ItemName: 11 (Sudarshana, Sahasrara, Trishula, 8x "X's Essence").
- Item\ItemHelpMess: 3 (114–116), 155 chars, tags <item_tgt>.
- Garden\SpeechType 13 tabelas: 1 cada no índice 0 (008_Girl: 2, sendo o
  2º artefato de deslocamento; índice 0 = duplicata do índice 2, tradução
  oficial reaproveitável). Total 14 entradas, ~994 chars.
Buraco zero (20): BadStatusMessage, SkillInfoMess, StatusConditionName,
StatusConditionHelpMess, npc_m060_navi, npc_m061_navi, TutorialWindow,
NaviDevil_Dev114/144/280/316/356, MissionInfo, mm_em1580, mm_em2180,
DevilUIGraphicsLocalizedNameSortIdTable (numérica, sem strings — não incluir
a do mod; quebraria ordenação pt).
CharacterName (já na v4): 290 nomes injetados, nomes próprios mantidos.

## Caso Holawaka/Jack Frost (fora do caminho crítico)
Bug do mod pai: ela nem deveria aparecer naquele encontro (vanilla = Mokoi),
não é recrutável, só pak pai em pt já exibe Jack Frost. Registro técnico:
entrada 1046 nossa (despadding) = mod en exceto hash; label
NotUsed_CHR_NAME_* em todos os 290 mod-only; premissa "funciona em inglês"
nunca confirmada. Testes futuros possíveis: hash do mod só na 1046; label
302->5 (CHR_NAME_1046); CharacterName en inteira sob pt com pak verificado.

## Plano de execução ordenado
1. DevilRace + ItemName/ItemHelpMess (rápido, visível em batalha/status).
2. SkillName 215 nomes (lotes 950–1049, 1050–1149, 1150–1197; reaproveitar
   26 oficiais; Summon: -> Invocar: padrão a confirmar).
3. SkillHelpMess 371 descrições (lotes por faixa: 0–499, 500–949,
   950–1231; glossário de tags/termos oficiais pt).
4. DevilProfile 263 perfis em 6 lotes acima.
5. LoadingMess 45 (reaproveitar tradução dos perfis correspondentes).
6. GardenSpeech índice 0 (copiar tradução oficial do índice 2).
Cada lote: mescla sobre base pt oficial, injeção slot exato ou comprimento
livre com Size em offset_hash-31 = 55+payload, cabeçalho offsets 16/53,
contagem offset 33 quando anexar, SerialSize do .uasset oficial; validações:
re-extração, Size 100%, zero NOT USED onde mod tem texto, diffs só nos
índices injetados, nativos pt byte a byte, tags preservadas; teste em jogo
por lote antes do próximo.
