# Holawaka (1046) — varredura das tabelas não-L10N do mod (2026-12-27)

Premissas (desta rodada): 1046 vira template dummy em batalha em qualquer
idioma; o encontro usa 1046; teste de label falhou. Pergunta desta frente:
falta o 1046 em alguma tabela de registro onde os outros devils novos estão?

Controles: 1041 Gu Huo Niao, 1042 Hannya, 1047 Stolas, 1052 Daphne
(funcionamento presumido); nativos 58 Jack Frost, 63 Mahamayuri, 69 Mokoi.
Fonte: a extração do pak do mod,
fora de L10N. Arquivos puxados para `tabelas-mod/`; script reproduzível
`varredura-tabelas.py` (TBCR parseado; DataTable UE parseada com a name
table do `.uasset` em offset 193; raw i32 só com contexto entre controles).

## Veredito

**Nenhuma ausência discriminante do 1046.** Em toda tabela de registro/
lookup examinada, o 1046 está presente exatamente como 1041/1042/1047/1052.
As únicas ausências são compartilhadas por todos os novos (e portanto só
viram suspeitas se os controles também forem dummy em batalha — o que não
está confirmado). Não há, fora de L10N, uma "tabela de devils válidos"
sem o 1046.

## Inventário (fora de L10N)

- `Blueprints\Gamedata\BinTable\` — 36 `.uexp`: Devil\NKMBaseTable;
  Unite\UniteTable+UniteCombineTable; Map\EncountData, EventEncountData,
  NaviDevilData, NaviDevilMessage\NaviDevil_Dev{114,144,280,316,356};
  Battle\Skill\SkillData, SkillInfoData (+SkillName/HelpMess);
  Item\ItemTable (+Item_N\ItemTable), ItemName/HelpMess;
  UIGraphcis\DevilUIGraphicsTable; Common\CharacterName, DevilRace,
  LoadingMess; Camp\Status\DevilProfile, StatusCondition{Name,HelpMess};
  Mission\MissionTable, MissionInfo, mm_em{1580,2180};
  Event\EventUnitePosition, EventMessage\npc_m06{0,1}_navi;
  Battle\Common\BadStatusMessage; CommonWindow\TutorialWindow.
  **Não existe tabela de compêndio/fusão separada além de Unite\*.**
- `Blueprints\Common\AssetTable\` — DevilAssetTable (559.715 B),
  EncountPostTable\{EncountPost,EventEncountPost}DataTable,
  CharaBaseTable\{BadStatus,DeadAction}ParticlesTable.
- `Blueprints\Map\` — Garden\Tables\GardenDevil{Param,UniqueMsg}Table,
  GardenTalkHeightOverrideTable; Encount\Mover\ParamTable\MapSymbolParamTable;
  Gimic\Daath\NaviDevilParamTable.
- `Blueprints\Battle\` — Table\AI\BattleEnemyAIList,
  Table\Effect\BattleSkillActionList_Raw, FrameWork\Actors\F{MagatsuhiDevil,Steal}SkillTable,
  FrameWork\Talk\TalkQuizCameraTable; Logic\AI\Enemy\BtlAI_eNNN (por inimigo);
  Blueprint\SkillAction\{Common,Skill,Guest\Npc609,Npc611}.
- `Blueprints\Camp\Status\` — PartyStatusCameraOffsetTable,
  TalkCameraOffsetTable, Status{,Battle}CameraSetUpTable (+cópias StatusCondition*).
- `Blueprints\Character\Devil\DevNNNN\` — BP do ator por devil
  (Dev1046 existe; idem Dev1041/1042/1047/1052), Character\Base.
- `Blueprints\Event\Script\` — NaviDevil\BP_EventNaviDevil150_Hathor,
  esNPC_m06{0,1}, SubMission\M060. `Blueprints\UI\` sem tabelas.
- `Design\` — Character\Devil\dev1046_holawaka (mesh/anim/material/textura,
  AN_dev1046_MotionTable), Effect, Map, UI\{CharaIcon,LoadingCharaIcon\dev_L_1046,Icon}.
  O `dev519` do DevilUIGraphicsTable é ID de gráfico/ícone, não o ator.
- `Sound\` — DevilVoice\BP_DevilVoiceAssetMap; CueSheet\Devil\Devil_vo.
  Sem pasta de voz dev1046 nem dev1047 no mod (voz vem da base/outro pak).
- `Level\Map\{M035\Battle,M114\Area01}` — só mapas, sem tabela de devil.
- L10N (referência): só en/zh-Hans/zh-Hant; DevilUIGraphicsLocalizedNameSortIdTable
  existe só dentro de L10N.

## Evidência por tabela (1046 vs controles)

Presente, estruturalmente validado:

- **DevilAssetTable** (registro ator/modelo): DataTable 1201 rows
  (DevilID, ClassAssetID, PlayerBaseAssetID, DMAssetID, DevilPostData).
  Row 1046 `1046_リザーブ`, DevilID=1046,
  ClassAssetID=`/Game/Blueprints/Character/Devil/Dev1046/Dev1046.Dev1046_C`,
  DMAssetID=`.../Dev1046/DM_dev1046.DM_dev1046` — padrão idêntico a
  1041/1042/1047/1052. DevilPostData (261 B): nenhum byte onde os 4
  controles concordam e o 1046 difere.
- **NKMBaseTable**: sec0 1201×464 + sec1 1201×368, record 1046 com
  ID/campo1=1046 nas duas. Varredura de anomalia por byte (1046 vs
  controles + frequência em 785 válidos/416 dummy do CharacterName):
  só afinidades 125 vs 100 (bytes 292/360 sec0, 204/272 sec1) e byte357
  sec1 =1 (160/785 válidos) — nada com cara de flag dummy.
- **DevilUIGraphicsTable** 1201×44: record 1046 → `dev519` (ícone existe
  em Design\UI\CharaIcon\Textures\dev519); controles dev514/515/520/525.
  Sem byte anômalo.
- **UniteCombineTable** (fusão, 6.808.875 B): 1046 ocorre 1× como i32
  @1.208.292 no mesmo contexto dos controles (1042 @4.583.820,
  1047 @1.747.816, 1052 @757.428; 1041 2×). **UniteTable** (TBCR,
  12 seções de listas empacotadas): nenhum ID de devil em claro, p/ ninguém.
- **SkillData** sec6 1200×196, campo@32 = devil dono da skill única:
  1046 → rec245 `Npc609_sk_203`; 1041 rec240, 1042 rec241, 1047 rec246
  `Npc611_sk_607`, 1052 rec251. Skills do record NKM 1046 presentes.
- **GardenDevilParamTable** DataTable 574 rows: row505 DevilID=1046
  (rótulo `1046_モスマン`, reuso de modelo do jardim; controles idem
  com rótulos de outros). **GardenDevilUniqueMsgTable**: 1046 1× como controles.
- **PartyStatusCameraOffsetTable / TalkCameraOffsetTable** DataTable
  1201 rows DevilId: 1046 presente. StatusCameraSetUpTable: presente;
  StatusBattleCameraSetUpTable: 1046 presente e **1052 ausente** (inverso).
- **BattleSkillActionList_Raw**: 1046 1×, igual aos controles.
- **BP_DevilVoiceAssetMap**: chave 1046 presente 1× (valor de voz 0,
  igual ao 1042; 1047=11, 1052=52). Nenhum nome dev1041–1052 na name
  table — voz dos novos não é registrada aqui p/ ninguém.
- **Ator/modelo/animação**: Dev1046 BP + AnimBP (8.437/50.577 B, mesmo
  tamanho do Dev1047), dev1046_holawaka com SK/AN/MotionTable/texturas,
  dev_L_1046 loading icon. Name table do BP referencia
  `dev1046_vo_holawaka` e `SK_dev1046`, espelhando o Dev1047.

Ausente, mas para **todos** os novos (não discrimina o 1046):

- BattleEnemyAIList: DataTable 224 rows `BtlAI_e000`–`e223`, sem devil ID.
- NaviDevilData (2087×84 + 26×12), NaviDevilParamTable (26 rows,
  enum E_NAVI_DEVIL só com navis vanilla): nenhum novo é navi.
- ItemTable/ItemTable_N: nenhum ID >1000 em claro (essência não referencia
  devil ID diretamente aqui).
- FMagatsuhiDevilSkillTable, FStealSkillTable, BadStatus/DeadAction
  ParticlesTable, GardenTalkHeightOverrideTable, TalkQuizCameraTable,
  EventEncountData, MissionTable: sem os novos.
- EncountData/MapSymbolParamTable/EncountPostDataTable: já analisados
  (encontro usa 1046) — fora do escopo desta rodada.

## Conclusão / próximos suspeitos

A hipótese "falta registro do 1046 numa tabela do mod" **não se sustenta**
fora de L10N: ator, parâmetros, UI, fusão, skill única, garden, câmeras,
voz (chave) e ação de batalha registram o 1046 igual aos vizinhos.
Restam, fora desta frente: (1) semântica de campo específico do record
NKM/DevilPostData que a varredura por byte não captura (ex.: skill/trait
inválida — conferir IDs de skill do record 1046 contra SkillData);
(2) interior do BP Dev1046 (propriedades do DevilBase) vs Dev1047;
(3) DLL/UE4SS ou código do jogo validando o ID contra lista interna;
(4) se Daphne/Stolas também forem dummy em batalha, as ausências
compartilhadas acima (AI list, voz) voltam a ser suspeitas — confirmar
um controle em batalha separa isso.
