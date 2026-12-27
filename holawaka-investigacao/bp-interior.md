# Holawaka 1046 — interior do BP, DevilPostData, SkillData, VoiceMap (2026-12-27)

## 1. BP do ator Dev1046 vs Dev1047 (Stolas), Dev1052 (Daphne), Dev1045 (Apsaras A)

| BP | .uasset | .uexp | md5 .uexp | names | imports | exports |
|---|---|---|---|---|---|---|
| Dev1045 Apsaras A | 14403 | 8163 | `1bd4cf8bfd4c0298826f6327cd67e228` | 245 | 99 | 29 |
| Dev1046 Holawaka | 15377 | 8437 | `f97306001b2e5cf60b5ce8af2e0d259d` | 265 | 100 | 32 |
| Dev1047 Stolas | 15367 | 8437 | `f97306001b2e5cf60b5ce8af2e0d259d` | 265 | 100 | 32 |
| Dev1052 Daphne | 15057 | 8041 | `0dccd612573cf7704d442096227b4041` | 276 | 97 | 30 |

**`Dev1046.uexp` e byte-identico ao `Dev1047.uexp`: True** (8.437 B, mesmo md5). Diff binario normalizado 1046x1047 = zero bytes: toda propriedade serializada do ator (CDO, componentes, SCS, bytecode) tem o mesmo valor nos dois; a identidade de cada um entra so pela name table/imports do `.uasset` (mesh/AnimBP/MotionTable/voz proprios). Nao existe, portanto, campo do `.uexp` com dummy/58/0 na Holawaka onde o Stolas tenha o proprio ID — nem campo algum diferente.

- Normalizado (ID/nome trocados) 1046 x 1047: names so-1046=0 so-1047=0; imports so-1046=[] so-1047=[]; exports so-1046=[] so-1047=[] (diferencas = conjunto de componentes do modelo: 1046/1047 Eye/Head/Leg/StepSmoother; 1045 Eye/Head/Floating/Destructible; 1052 Body/Eye/Face/Floating; e a voz, ausente na 1052).
- Normalizado (ID/nome trocados) 1046 x 1052: names so-1046=52 so-1052=63; imports so-1046=[('/Game/Blueprints/Character/Base/CharaHeadComponent', 'CharaHeadComponent_C', 'Default__CharaHeadComponent_C'), ('/Game/Blueprints/Character/Base/CharaLegComponent', 'CharaLegComponent_C', 'Default__CharaLegComponent_C'), ('/Game/Blueprints/Character/Base/CharaStepSmootherComponent', 'CharaStepSmootherComponent_C', 'Default__CharaStepSmootherComponent_C'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaHeadComponent'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaLegComponent'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaStepSmootherComponent'), ('/Script/CoreUObject', 'Package', '/Game/Sound/CueSheet/Devil/Devil_vo/devXXXX_vo_NAME/devXXXX_vo'), ('/Script/CriWareRuntime', 'SoundAtomCueSheet', 'devXXXX_vo'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaHeadComponent_C'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaLegComponent_C'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaStepSmootherComponent_C')] so-1052=[('/Game/Blueprints/Character/Base/CharaBodyComponent', 'CharaBodyComponent_C', 'Default__CharaBodyComponent_C'), ('/Game/Blueprints/Character/Base/CharaFloatingComponent', 'CharaFloatingComponent_C', 'Default__CharaFloatingComponent_C'), ('/Script/CoreUObject', 'Class', 'CharaFaceComponent'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaBodyComponent'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaFloatingComponent'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaBodyComponent_C'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaFloatingComponent_C'), ('/Script/Project', 'CharaFaceComponent', 'Default__CharaFaceComponent')]; exports so-1046=['Head_GEN_VARIABLE', 'LeftLeg_GEN_VARIABLE', 'RightLeg_GEN_VARIABLE', 'SCS_Node', 'StepSmoother_GEN_VARIABLE'] so-1052=['Body_GEN_VARIABLE', 'Face_GEN_VARIABLE', 'Floating_GEN_VARIABLE'] (diferencas = conjunto de componentes do modelo: 1046/1047 Eye/Head/Leg/StepSmoother; 1045 Eye/Head/Floating/Destructible; 1052 Body/Eye/Face/Floating; e a voz, ausente na 1052).
- Normalizado (ID/nome trocados) 1046 x 1045: names so-1046=40 so-1045=20; imports so-1046=[('/Game/Blueprints/Character/Base/CharaLegComponent', 'CharaLegComponent_C', 'Default__CharaLegComponent_C'), ('/Game/Blueprints/Character/Base/CharaStepSmootherComponent', 'CharaStepSmootherComponent_C', 'Default__CharaStepSmootherComponent_C'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaLegComponent'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaStepSmootherComponent'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaLegComponent_C'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaStepSmootherComponent_C')] so-1045=[('/Game/Blueprints/Character/Base/CharaFloatingComponent', 'CharaFloatingComponent_C', 'Default__CharaFloatingComponent_C'), ('/Script/CoreUObject', 'Class', 'DestructibleComponent'), ('/Script/CoreUObject', 'Package', '/Game/Blueprints/Character/Base/CharaFloatingComponent'), ('/Script/CoreUObject', 'Package', '/Script/ApexDestruction'), ('/Script/Engine', 'BlueprintGeneratedClass', 'CharaFloatingComponent_C')]; exports so-1046=['LeftLeg_GEN_VARIABLE', 'RightLeg_GEN_VARIABLE', 'SCS_Node', 'SCS_Node', 'StepSmoother_GEN_VARIABLE'] so-1045=['Destructible_GEN_VARIABLE', 'Floating_GEN_VARIABLE'] (diferencas = conjunto de componentes do modelo: 1046/1047 Eye/Head/Leg/StepSmoother; 1045 Eye/Head/Floating/Destructible; 1052 Body/Eye/Face/Floating; e a voz, ausente na 1052).

### CDO (Default__DevXXXX_C) e CharaParam — propriedades DevilBase/CharaParam


**CDO**

| propriedade | tipo | 1045 Apsaras A | 1046 Holawaka | 1047 Stolas | 1052 Daphne |
|---|---|---|---|---|---|
| UberGraphFrame | StructProperty | PointerToUberGraphFrame c000000000000000 | PointerToUberGraphFrame cd00000000000000 | PointerToUberGraphFrame cd00000000000000 | PointerToUberGraphFrame d900000000000000 |
| m_SpawnPerformance | ByteProperty | E_DEVIL_PERFORMANCE_TYPE -> E_DEVIL_PERFORMANCE_TYPE::NewEnumerator20 | E_DEVIL_PERFORMANCE_TYPE -> E_DEVIL_PERFORMANCE_TYPE::NewEnumerator4 | E_DEVIL_PERFORMANCE_TYPE -> E_DEVIL_PERFORMANCE_TYPE::NewEnumerator4 | E_DEVIL_PERFORMANCE_TYPE -> E_DEVIL_PERFORMANCE_TYPE::NewEnumerator34 |
| m_SpawnCompositeMotion | SoftObjectProperty | /Game/Design/Character/Devil/devXXXX_NAME/Anim/AN_devXXXX_02idleB.AN_devXXXX_02idleB | /Game/Design/Character/Devil/devXXXX_NAME/Anim/AN_devXXXX_02idleB.AN_devXXXX_02idleB | /Game/Design/Character/Devil/devXXXX_NAME/Anim/AN_devXXXX_02idleB.AN_devXXXX_02idleB | — (nao serializada = default) |
| HeadIKEnableFlag | BoolProperty | bool=1 | bool=1 | bool=1 | — (nao serializada = default) |
| EyeIKEnableFlag | BoolProperty | bool=1 | bool=1 | bool=1 | bool=1 |
| FloatingIKEnableFlag | BoolProperty | bool=1 | — (nao serializada = default) | — (nao serializada = default) | bool=1 |
| Mesh | ObjectProperty | CharacterMesh0 | CharacterMesh0 | CharacterMesh0 | CharacterMesh0 |
| CapsuleComponent | ObjectProperty | CollisionCylinder | CollisionCylinder | CollisionCylinder | CollisionCylinder |
| OnTransformUpdated | MulticastInlineDelegateProperty | 0100000005000000c500000000000000 | 0100000005000000d200000000000000 | 0100000005000000d200000000000000 | 0100000005000000de00000000000000 |
| VoiceCueSheet | ObjectProperty | devXXXX_vo | devXXXX_vo | devXXXX_vo | — (nao serializada = default) |
| RootComponent | ObjectProperty | CollisionCylinder | CollisionCylinder | CollisionCylinder | CollisionCylinder |
| LegIKEnableFlag | BoolProperty | — (nao serializada = default) | bool=1 | bool=1 | — (nao serializada = default) |
| m_SpawnMotion | SoftObjectProperty | — (nao serializada = default) | — (nao serializada = default) | — (nao serializada = default) | /Game/Design/Character/Devil/devXXXX_NAME/Anim/AN_devXXXX_02idleB.AN_devXXXX_02idleB |
| BodyIKEnableFlag | BoolProperty | — (nao serializada = default) | — (nao serializada = default) | — (nao serializada = default) | bool=1 |

**CharaParam_GEN_VARIABLE**

| propriedade | tipo | 1045 Apsaras A | 1046 Holawaka | 1047 Stolas | 1052 Daphne |
|---|---|---|---|---|---|
| m_DefenseArea | FloatProperty | 40 | 70 | 70 | 90 |
| m_AttackReach | FloatProperty | 100 | 100 | 100 | 200 |
| m_IsInterpAttackMotion | BoolProperty | bool=1 | bool=1 | bool=1 | — (nao serializada = default) |
| m_InterpAttackMotionBlendTime | FloatProperty | 0.5 | 0.6 | 0.6 | — (nao serializada = default) |
| m_EncMaxScale | FloatProperty | 1.1 | — (nao serializada = default) | — (nao serializada = default) | 1.2 |
| m_EncMinScale | FloatProperty | 1.06 | 0.96 | 0.96 | 1.2 |
| m_EncCameraScale | FloatProperty | 0.9 | 1.1 | 1.1 | — (nao serializada = default) |
| m_EncEffectScale | FloatProperty | 0.9 | — (nao serializada = default) | — (nao serializada = default) | — (nao serializada = default) |
| m_EncUpliftingEffectScale | FloatProperty | 0.9 | 1.2 | 1.2 | 1.3 |
| m_BattleCamCategory | TextProperty | FText categoria=LL (54B, GUID+letra) | FText categoria=M (53B, GUID+letra) | FText categoria=M (53B, GUID+letra) | FText categoria=L (53B, GUID+letra) |
| m_NkmScale | FloatProperty | — (nao serializada = default) | 0.9 | 0.9 | — (nao serializada = default) |
| m_NkmCameraScale | FloatProperty | — (nao serializada = default) | 1.2 | 1.2 | — (nao serializada = default) |
| m_NkmEffectScale | FloatProperty | — (nao serializada = default) | 1.1 | 1.1 | — (nao serializada = default) |
| m_NkmUpliftingEffectScale | FloatProperty | — (nao serializada = default) | 1.1 | 1.1 | 1.1 |
| m_IsWarpAtIntroductionMelee | BoolProperty | — (nao serializada = default) | — (nao serializada = default) | — (nao serializada = default) | bool=1 |

**CharacterMesh0**

| propriedade | tipo | 1045 Apsaras A | 1046 Holawaka | 1047 Stolas | 1052 Daphne |
|---|---|---|---|---|---|
| AnimClass | ObjectProperty | DevXXXX_AnimBP_C | DevXXXX_AnimBP_C | DevXXXX_AnimBP_C | DevXXXX_AnimBP_C |
| SkeletalMesh | ObjectProperty | SK_devXXXX | SK_devXXXX | SK_devXXXX | SK_devXXXX |
| bRenderCustomDepth | BoolProperty | bool=0 | bool=0 | bool=0 | bool=0 |
| LightingChannels | StructProperty | LightingChannels 29000000000000003500000000000000000000000000000000002a000000000000003500000000000000000000000000000001002b00000000000000350000000000000000000000000000000000c000000000000000 | LightingChannels 2f000000000000003b000000000000000000000000000000000030000000000000003b000000000000000000000000000000010031000000000000003b0000000000000000000000000000000000cd00000000000000 | LightingChannels 2f000000000000003b000000000000000000000000000000000030000000000000003b000000000000000000000000000000010031000000000000003b0000000000000000000000000000000000cd00000000000000 | LightingChannels 2e000000000000003d00000000000000000000000000000000002f000000000000003d000000000000000000000000000000010030000000000000003d0000000000000000000000000000000000d900000000000000 |
| AttachParent | ObjectProperty | CollisionCylinder | CollisionCylinder | CollisionCylinder | CollisionCylinder |
| AnimationData | StructProperty | — (nao serializada = default) | SingleAnimationPlayData e8000000000000008c000000000000000400000000000000009a99593fcd00000000000000 | SingleAnimationPlayData e8000000000000008c000000000000000400000000000000009a99593fcd00000000000000 | — (nao serializada = default) |

**Motion_GEN_VARIABLE**

| propriedade | tipo | 1045 Apsaras A | 1046 Holawaka | 1047 Stolas | 1052 Daphne |
|---|---|---|---|---|---|
| MotionTable | ObjectProperty | AN_devXXXX_MotionTable | AN_devXXXX_MotionTable | AN_devXXXX_MotionTable | AN_devXXXX_MotionTable |

### DevilID interno / flags / VoiceCueSheet

- Dev1045: nomes DevilID/ID na name table=[]; i32 cru do proprio ID no .uexp=0 ocorrencias; i32 cru 58 em [6274, 6602, 6932] (indice de FName: name[58]='BPVariableMetaDataEntry', nao o devil 58); import SoundAtomCueSheet=[('/Script/CriWareRuntime', 'SoundAtomCueSheet', -78, 'dev1045_vo')].
- Dev1046: nomes DevilID/ID na name table=[]; i32 cru do proprio ID no .uexp=0 ocorrencias; i32 cru 58 em [886, 2866] (indice de FName: name[58]='BndEvt__DevilMovement_K2Node_ComponentBoundEvent_0_CharaMovementUpdatedSignature__DelegateSignature', nao o devil 58); import SoundAtomCueSheet=[('/Script/CriWareRuntime', 'SoundAtomCueSheet', -80, 'dev1046_vo')].
- Dev1047: nomes DevilID/ID na name table=[]; i32 cru do proprio ID no .uexp=0 ocorrencias; i32 cru 58 em [886, 2866] (indice de FName: name[58]='BndEvt__DevilMovement_K2Node_ComponentBoundEvent_0_CharaMovementUpdatedSignature__DelegateSignature', nao o devil 58); import SoundAtomCueSheet=[('/Script/CriWareRuntime', 'SoundAtomCueSheet', -80, 'dev1047_vo')].
- Dev1052: nomes DevilID/ID na name table=[]; i32 cru do proprio ID no .uexp=0 ocorrencias; i32 cru 58 em [] (indice de FName: name[58]='Body_GEN_VARIABLE', nao o devil 58); import SoundAtomCueSheet=[].

Leitura: **nao ha DevilID interno no BP** (nem em 1045/1047/1052) — o ID vem de fora (DevilAssetTable/EncountData). Flags do CDO sao so os IKEnableFlag=true do conjunto de componentes de cada modelo (1046/1047: Leg+Head+Eye; 1045: Head+Eye+Floating; 1052: Eye+Body+Floating). VoiceCueSheet: 1046 e 1047 apontam cada um p/ a propria cue sheet inexistente no pak (`dev1046_vo_holawaka/dev1046_vo`, `dev1047_vo_stolas/dev1047_vo` — frente assets), 1045 idem, e a Daphne 1052 nem serializa a propriedade (default None). Se o Stolas funciona em batalha, a referencia de voz quebrada esta exonerada junto; ela so volta a ser suspeita se 1045/1047 tambem cairem no dummy e a 1052 nao.

## 2. DevilAssetTable row 1046 — DevilPostData decodificado

| ID | row | ClassAssetID | PlayerBaseAssetID | DMAssetID | ValidArea | VerticalMax | HorizontalMax | TallMax | PostChip nao-zero (idx:valor) |
|---|---|---|---|---|---|---|---|---|---|
| 58 Jack Frost | 058_ジャックフロスト | `/Game/Blueprints/Character/Devil/Dev058/Dev058.Dev058_C` | None | `/Game/Blueprints/Character/Devil/Dev058/DM_dev058.DM_dev058` | 7 | 3 | 4 | 140 | {6: 140, 7: 140, 11: 140, 12: 140, 13: 139, 16: 140, 17: 140} |
| 63 Mahamayuri | 063_リザーブ | `/Game/Blueprints/Character/Devil/Dev063/Dev063.Dev063_C` | None | `/Game/Blueprints/Character/Devil/Dev063/DM_dev063.DM_dev063` | 9 | 3 | 8 | 250 | {6: 250, 7: 250, 8: 250, 11: 250, 12: 250, 13: 250, 16: 250, 17: 250, 18: 250} |
| 69 Mokoi | 069_モコイ | `/Game/Blueprints/Character/Devil/Dev069/Dev069.Dev069_C` | None | `/Game/Blueprints/Character/Devil/Dev069/DM_dev069.DM_dev069` | 5 | 3 | 4 | 135 | {7: 135, 8: 135, 11: 135, 12: 135, 13: 135} |
| 1041 Gu Huo Niao | 1041_リザーブ | `/Game/Blueprints/Character/Devil/Dev1041/Dev1041.Dev1041_C` | None | `/Game/Blueprints/Character/Devil/Dev1041/DM_dev1041.DM_dev1041` | 9 | 3 | 6 | 162 | {6: 162, 7: 162, 8: 162, 11: 162, 12: 162, 13: 162, 16: 162, 17: 162, 18: 162} |
| 1042 Hannya | 1042_リザーブ | `/Game/Blueprints/Character/Devil/Dev1042/Dev1042.Dev1042_C` | None | `/Game/Blueprints/Character/Devil/Dev1042/DM_dev1042.DM_dev1042` | 9 | 3 | 8 | 240 | {6: 240, 7: 240, 8: 240, 11: 240, 12: 240, 13: 240, 16: 240, 17: 240, 18: 240} |
| 1045 Apsaras A | 1045_リザーブ | `/Game/Blueprints/Character/Devil/Dev1045/Dev1045.Dev1045_C` | None | `/Game/Blueprints/Character/Devil/Dev1045/DM_dev1045.DM_dev1045` | 9 | 4 | 9 | 250 | {6: 250, 7: 250, 8: 250, 11: 250, 12: 250, 13: 250, 16: 250, 17: 250, 18: 250} |
| 1046 Holawaka | 1046_リザーブ | `/Game/Blueprints/Character/Devil/Dev1046/Dev1046.Dev1046_C` | None | `/Game/Blueprints/Character/Devil/Dev1046/DM_dev1046.DM_dev1046` | 6 | 3 | 6 | 180 | {11: 180, 12: 180, 13: 180, 16: 180, 17: 180, 18: 179} |
| 1047 Stolas | 1047_リザーブ | `/Game/Blueprints/Character/Devil/Dev1047/Dev1047.Dev1047_C` | None | `/Game/Blueprints/Character/Devil/Dev1047/DM_dev1047.DM_dev1047` | 6 | 3 | 6 | 180 | {11: 180, 12: 180, 13: 180, 16: 180, 17: 180, 18: 180} |
| 1052 Daphne | 1052_リザーブ | `/Game/Blueprints/Character/Devil/Dev1052/Dev1052.Dev1052_C` | None | `/Game/Blueprints/Character/Devil/Dev1052/DM_dev1052.DM_dev1052` | 9 | 3 | 8 | 228 | {6: 228, 7: 228, 8: 228, 11: 228, 12: 228, 13: 228, 16: 228, 17: 228, 18: 228} |

DevilPostData e a struct `DevilPosData_Raw` (footprint de posicao em batalha): ValidArea/VerticalMax/HorizontalMax/TallMax + PostChip[25] de alturas. A 1046 (6/3/6/180, 6 celulas ~180) e clone da 1047 (identica exceto uma celula 179 vs 180 — o Jack Frost 58 tem o mesmo padrao 139 vs TallMax 140). PlayerBaseAssetID=None em 1201/1201 rows (todas, incl. nativos). ValidArea=celulas nao-zero e TallMax=max(PostChip) valem na 1046 e em 1190/1201 rows (excecoes [28, 48, 81, 685, 972, 973, 1075, 1076, 1095, 1096, 1097] sao clones de doador, sem relacao com dummy). Nenhum campo zerado/invalido: ValidArea 6 ocorre em 75 rows, TallMax 180 em 36. **Nada corrigivel aqui.**

## 3. SkillData rec245 `Npc609_sk_203` — nao e skill da Holawaka

Sec6 e 1200x196 com campo@32 sequencial 801..2000 (sequencial=True): e o **skill ID**, nao devil dono (sec0 idem 1..400). A coincidencia skill 1046 = devil 1046 enganou a varredura anterior. Skill 1046 = `Summon: Thor`, usada no NKM pelo Law Hero 977 (sec0+sec1); skill 1047=`Summon: Vishnu` idem Law Hero; skill 1052=`Thunderous Hammer` Thor A 978. Nenhuma das tres esta na lista de skills do devil de mesmo numero (1046: Agi/Bouncing Claw/Dia/Light Mana Aid/Hama).

| rec | nome | skill ID | SkillName | i32@36..80 |
|---|---|---|---|---|
| 240 | sk_816 | 1041 | The Riddle of the Sphinx | [0, 151126166, 538976263, 253, 46780, 972, 17631497, 33621250, 16777473, 0, 100, 100] |
| 241 | sk_721 | 1042 | Frostar | [0, 151060580, 538976263, 14, 47961, 975, 17630983, 33621250, 33489153, 200, 100, 100] |
| 242 | Npc609_sk_202 | 1043 | Summon: Quetzalcoatl | [0, 50331688, 538976257, 457, 29720, 955, 17629441, 33555714, 33555203, 70, 100, 100] |
| 243 | Npc611_sk_804 | 1044 | Summon: Lilith | [0, 134283399, 538976262, 192, 33600, 955, 17630726, 33621250, 16777473, 235, 100, 100] |
| 244 | Npc611_sk_605 | 1045 | Summon: Yama | [0, 134283339, 538976262, 253, 46780, 955, 17630726, 33555714, 16777473, 300, 100, 100] |
| 245 | Npc609_sk_203 | 1046 | Summon: Thor | [0, 83886155, 538976259, 457, 29720, 977, 17629955, 33555714, 34210049, 275, 100, 100] |
| 246 | Npc611_sk_607 | 1047 | Summon: Vishnu | [0, 117506148, 538976261, 457, 29720, 977, 17630469, 33621250, 16777473, 150, 100, 100] |
| 251 | sk_310 | 1052 | Thunderous Hammer | [0, 83886130, 538976259, 457, 29720, 978, 17629955, 33555714, 46661889, 300, 100, 100] |
- rec245 Npc609_sk_203: bytes categoricos raros (<2%): ['byte43=5 (23/1199)', 'byte44=3 (23/1199)', 'byte60=3 (23/1199)', 'byte61=3 (21/1199)', 'byte70=10 (2/1199)', 'byte172=3 (16/1199)', 'byte177=1 (14/1199)'] — parametros de skill (custo/potencia/anim), todos com precedentes na populacao; o rec251 (controle) tem ate um byte84=50 com 1/1199. Nenhum campo invalido/zerado onde os outros tem valor. **Nada corrigivel aqui** (e nem e dela).
- rec246 Npc611_sk_607: bytes categoricos raros (<2%): ['byte157=8 (23/1199)'] — parametros de skill (custo/potencia/anim), todos com precedentes na populacao; o rec251 (controle) tem ate um byte84=50 com 1/1199. Nenhum campo invalido/zerado onde os outros tem valor. **Nada corrigivel aqui** (e nem e dela).
- rec251 sk_310: bytes categoricos raros (<2%): ['byte43=5 (23/1199)', 'byte44=3 (23/1199)', 'byte60=3 (23/1199)', 'byte61=3 (21/1199)', 'byte70=200 (6/1199)', 'byte84=50 (1/1199)'] — parametros de skill (custo/potencia/anim), todos com precedentes na populacao; o rec251 (controle) tem ate um byte84=50 com 1/1199. Nenhum campo invalido/zerado onde os outros tem valor. **Nada corrigivel aqui** (e nem e dela).

## 4. BP_DevilVoiceAssetMap — 1046 nao tem valor 0; ela nao esta no mapa

`DevilMap`: TMap<Int devilID, Struct{VoiceMap: TMap<EDevilVoiceType, SoftObject cue sheet>}>, 379 entradas serializadas, 374 chaves unicas 1..1134 (duplicadas [1124, 1010, 139, 1125, 1122], mesmo conteudo). Valor de uma chave = mapa de linhas de voz (Damage/Dead/Attack/Skill_*/DevilTalk_*...) p/ cue sheets `devNNN_vo_*`; contagens internas [(5, 4), (6, 2), (7, 6), (8, 5), (9, 3), (16, 1), (23, 1), (25, 68), (26, 61), (27, 61), (28, 86), (29, 47), (30, 24), (31, 4), (32, 1)] — **nenhuma entrada tem valor/contagem 0**.

| ID | no DevilMap? | linhas | origem das cue sheets |
|---|---|---|---|
| 58 Jack Frost | sim | 29 | {'dev058_vo_jackfrost': 29} |
| 63 Mahamayuri | **ausente** | — | — |
| 69 Mokoi | sim | 29 | {'dev069_vo_mokoi': 29} |
| 1041 Gu Huo Niao | sim | 26 | {'dev305_vo_leanan_sidhe': 26} |
| 1042 Hannya | **ausente** | — | — |
| 1045 Apsaras A | **ausente** | — | — |
| 1046 Holawaka | **ausente** | — | — |
| 1047 Stolas | **ausente** | — | — |
| 1052 Daphne | sim | 29 | {'dev051_vo_titania': 29} |
- usable: 322/546 presentes, 224 ausentes.
- mod usable: 41/109 presentes, 68 ausentes.
- nativo usable: 281/437 presentes, 156 ausentes.
- enc_mod (com encontro): 2/22 presentes, 20 ausentes (presentes: [1041, 1052]).

Correcao da premissa: os 'valores' 1046=0 / 1042=0 / 1047=11 / 1052=52 da varredura anterior eram leitura crua de i32 (ocorrencias cruas: {1042: [25754], 1046: [25794], 1047: [25814], 1052: [25914, 28758]} — indices de FName dentro de entradas alheias, nao chaves). Decodificado, **1042, 1045, 1046 e 1047 simplesmente nao tem entrada**; 1041 empresta a voz da Leanan Sidhe (dev305) e 1052 a da Titania (dev051). Ausencia e o normal: 224/546 usable, 68/109 mod usable e 20/22 dos mod com encontro nao tem entrada (so 1041 e 1052 tem). Valor 0 nao existe no mapa; ausencia = sem linhas de voz registradas (silencio/sem talk), nao dummy. **Nada corrigivel aqui** — e se Hannya/Stolas funcionam em batalha, ausencia de voz esta exonerada por eles tambem.

## Veredito

Nenhum campo corrigivel nas quatro frentes:

1. **BP do ator**: `.uexp` da Holawaka byte-identico ao do Stolas; sem
   DevilID interno em nenhum dos quatro BPs; componentes/flags/CharaParam
   sao o template do lote (escalas e categoria de camera M iguais ao
   Stolas). O unico ponteiro quebrado e VoiceCueSheet -> cue sheet
   inexistente, compartilhado com 1045/1047 (a Daphne 1052 nao tem a
   propriedade).
2. **DevilPostData**: footprint de posicao sao, clone do Stolas; nenhum
   zero/invalido.
3. **SkillData rec245**: nao e skill dela (skill ID 1046 = Summon: Thor do
   Law Hero); record valido.
4. **VoiceMap**: 1046 ausente como 224/546 usable e 20/22 enc_mod; nao ha
   valor 0.

Com NKM, assets e tabelas de registro ja exonerados, sobra: (a) a
referencia de voz quebrada do lote 1045-1058 — discriminada olhando
Stolas/Apsaras A vs Daphne em batalha; ou (b) validacao fora dos dados do
mod (DLL/UE4SS ou lista interna do jogo). Nao ha edicao de campo unico,
nos arquivos examinados, que destrave a Holawaka sem afetar o Stolas
identico.

