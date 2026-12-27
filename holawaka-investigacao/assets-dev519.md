# Holawaka 1046 — frente assets de modelo/ator/animação (2026-12-27)

Fonte: a extração do pak do mod
(35.868 entradas escaneadas por busca recursiva; nada montado/alterado no PC).
Arquivos baixados p/ VM só p/ leitura de strings: blueprints de ator/AnimBP
1044–1058 (amostra), MotionTable 1046/1052, SK 1046/1047/1052, ícone dev519,
`DevilAssetTable.uasset/.uexp`, `BP_DevilVoiceAssetMap.uasset/.uexp`.

## 1. Nomenclatura: dev519 é só o ícone; o modelo é dev1046

`DevilUIGraphicsTable.uexp` (local, TBCR, 1201 registros de 44 B, campo
gráfico em +4): 1044 Seere=dev517, 1045 Apsaras A=dev518, **1046
Holawaka=dev519**, 1047 Stolas=dev520, 1048 Victor=dev521, 1049
Amon-Ra=dev522, 1050 Haoma=dev523, 1051 Fionn A=dev524, **1052
Daphne=dev525**, 1053 Ahura Mazda=dev526.

Busca recursiva por `dev519` no pak inteiro: **só 2 arquivos**, o ícone
`Design\UI\CharaIcon\Textures\dev519.uasset` (712 B) + `.uexp` (131.314 B).
Idêntico em tamanho a dev518/dev520/dev525 (712/131.314) — ícone presente,
não-zero, padrão. Strings do `.uasset`: só
`/Game/Design/UI/CharaIcon/Textures/dev519`. Busca por `519` só acha além
disso um `00519_streaming__1_` dentro de `dev957_vo_herione` (irrelevante).

Modelo/ator/animação usam o **ID do demônio**, não o gráfico UI:
`Design\Character\Devil\dev1046_holawaka\{Anim,Material,Mesh,Texture}` e
`Blueprints\Character\Devil\Dev1046\`. Estrutura geral: `Design\{Character
(Common,Devil),Effect,Map,UI}`, `Blueprints\{Battle,Camp,Character\Devil
(305 pastas),Common\AssetTable,Event,Gamedata\BinTable,Map,UI}`,
`Sound\{CueSheet\Devil\Devil_vo (113 pastas),DevilVoice}`.

## 2. Inventário dev1046 × vizinhos novos (busca pelo ID, pak inteiro)

| ID | entradas (arquivos) | ator BP .uasset/.uexp | AnimBP .uasset/.uexp | MotionTable .uexp | loading icon | voz (pasta) |
|---|---|---|---|---|---|---|
| 1044 Seere | 72 (69) | 13.956/7.104 | 16.745/50.577 | 2.022 | sim | **sim** dev1044_vo_seere |
| 1045 Apsaras A | 62 (60) | 14.403/8.163 | 16.749/50.577 | 2.022 | sim | não |
| **1046 Holawaka** | **38 (36)** | **15.377/8.437** | **16.757/50.577** | **2.022** | **sim** | **não** |
| 1047 Stolas | 47 (45) | 15.367/8.437 | 16.749/50.577 | 2.022 | não | não |
| 1052 Daphne | 42 (40) | 15.057/8.041 | 16.749/50.577 | 2.022 | não | não |

Conjunto dev1046 completo no padrão mínimo dos vizinhos:
- Anim: `01idleA, 02idleB, 03dmg, 04dying, 05attack, 06skill, 11run,
  MotionTable` (todos .uasset+.uexp; uexp 21.730–67.737 B). Mesmo conjunto
  em 1045/1047/1052; 1044 nem tem `11run`. idleA e idleB têm o mesmo
  tamanho de uexp (53.282) — também ocorre no Seere (27.499/27.499),
  não é anomalia única.
- Mesh: `SK_dev1046` (7.709/3.623.305) + `SK_dev1046_Skeleton`
  (4.882/22.074). Sem `.ubulk` de mesh, como os vizinhos.
- Material: `base01` + `eye`; Texture: `main_D` + `main_MSR`
  (.uasset+.uexp+.ubulk). Contagem de materiais/texturas varia por modelo
  (1045: 5 mat/7 tex; 1047: 3/5; 1052: 2/4) — 1046 enxuta, não faltante
  no sentido estrutural.
- Ícones: CharaIcon dev519 (acima) + `Design\UI\LoadingCharaIcon\
  dev_L_1046` (708/262.386). A pasta LoadingCharaIcon tem 65 pares e
  **para no 1046** (nenhum dev_L_1047+): ela é a última com loading icon,
  não uma faltante.
- Nenhum arquivo de tamanho zero (busca max_size=0 só retorna as 4
  subpastas), nenhum nome fora do padrão, nenhum par .uasset sem .uexp.

## 3. Referências internas (strings dos .uasset baixados)

Ator `Dev1046.uasset` referencia, tudo com caminho próprio correto:
`Dev1046_AnimBP`, `AN_dev1046_02idleB`, `AN_dev1046_MotionTable`,
`SK_dev1046` — e a voz (abaixo). Diff de strings normalizado
(1046→XXXX, holawaka→NAME) contra `Dev1047` (Stolas, mesmos componentes
Eye/Head/Leg/StepSmoother, uexp do ator idêntico em tamanho 8.437):
**zero strings exclusivas da Holawaka**. O blueprint do ator é template
do lote, sem anomalia própria.

`SK_dev1046.uasset`: materiais próprios base01+eye **mais**
`M_20_MD0_dev1006_base01` (material da Oshichi, existe no pak) e
PhysicsAsset emprestado `SK_dev147_PhAT` (Mothman, não está no pak —
vem do jogo base). Empréstimo de PhAT é padrão: Stolas usa o mesmo
dev147_PhAT, Daphne usa `SK_dev248_PhAT`.

Registro: `Blueprints\Common\AssetTable\DevilAssetTable.uasset`
(243.823 B) contém, em sequência com os vizinhos,
`/Game/Blueprints/Character/Devil/Dev1046/Dev1046(.Dev1046_C)` e
`.../DM_dev1046(.DM_dev1046)` — o ator 1046 **está registrado** na tabela
de assets (mapeamento linha→import no .uexp não decodificado; presença e
ordem na name table conferidas). `DM_dev1046` não existe como arquivo —
mas também não existe DM de nenhum vizinho novo: só 12 demônios antigos
têm `DM_dev*` no pak (24 arquivos); a tabela referencia DM para todos.

## 4. Referências quebradas — todas sistemáticas do lote, nenhuma única

1. **Voz**: o ator referencia
   `/Game/Sound/CueSheet/Devil/Devil_vo/dev1046_vo_holawaka/dev1046_vo`
   (propriedade VoiceCueSheet), mas **não há pasta dev1046_vo** — busca
   `1046` em `Sound\` = 0. As pastas de voz novas param em
   `dev1044_vo_seere` e retomam em `dev1059_vo_astaroth`. Padrão nos
   atores 1045–1058 (strings conferidas um a um): referenciam a própria
   voz inexistente 1045, **1046**, 1047, 1048, 1050, 1051, 1053, 1055,
   1057, 1058; **sem referência de voz** 1049 Amon-Ra, **1052 Daphne**,
   1054 Ameretat; 1056 Minotaur empresta `dev314_vo_kinki` (base).
   `BP_DevilVoiceAssetMap` também não tem nenhum dev10xx (só ids base
   até ~651; o dev519_vo que aparece lá é Glasyalabolas big, outra
   numeração).
2. **AnimBP**: referencia `AN_dev1046_81twist_PoseAsset` e
   `AN_dev1046_kutipaku`, inexistentes na pasta dela. Idêntico em
   1045/1047/1052 (cada um referencia os seus, também inexistentes);
   esses tipos de anim existem p/ outros demônios (44 kutipaku, 114
   81twist no pak).
3. **MotionTable**: referencia `AN_dev1046_51yes` e
   `AN_dev1046_13skill_ex1`, inexistentes. Idêntico na Daphne
   (51yes/13skill_ex1 dela também faltam; 358/314 arquivos desses tipos
   existem p/ outros).

## 5. Conclusão da frente

- Não há asset de modelo/ator/animação faltando, renomeado ou zerado
  **específico da Holawaka**: mesh, skeleton, 7 anims + MotionTable,
  materiais, texturas, AnimBP, ator, os dois ícones e o registro na
  DevilAssetTable estão presentes e no padrão dos vizinhos novos.
  Isso é coerente com o modelo dela aparecer em batalha.
- As únicas referências quebradas (voz, kutipaku/twist, 51yes/skill_ex1,
  DM) são **do lote inteiro** 1045–1058 (voz) ou de todos os amostrados
  (restantes). Se carregamento de ator/animação/voz derrubasse a
  instância p/ template dummy, os vizinhos com as mesmas referências
  quebradas cairiam junto — a Daphne 1052 só se livra da de voz.
- **Teste discriminante barato** (sem montar nada): olhar em batalha/
  fusão um vizinho com voz quebrada (Stolas 1047 ou Apsaras A 1045) e um
  sem referência de voz (Daphne 1052/Amon-Ra 1049/Ameretat 1054).
  Se Stolas/Apsaras também viram dummy e Daphne não → causa é a
  referência de voz do lote. Se todos funcionam menos a Holawaka →
  assets estão exonerados e a falha está a jusante (registro/lookup por
  idioma, como nas hipóteses (a)/(e) do RELATORIO.md). Se todos viram
  dummy → lote novo inteiro quebrado em batalha, não é caso Holawaka.
