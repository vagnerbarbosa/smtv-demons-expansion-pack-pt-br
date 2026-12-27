# SMT5V — Demon and Skill Expansion em pt-BR

![Status](https://img.shields.io/badge/status-validado%20em%20jogo-brightgreen)
![Idioma](https://img.shields.io/badge/idioma-pt--BR-blue)
![Plataforma](https://img.shields.io/badge/plataforma-PC%20%2F%20Steam-lightgrey)

Tradução para **português brasileiro** do conteúdo novo do mod
**Demons expansion pack** (Demon and Skill Expansion), de **CC Sims**,
para *Shin Megami Tensei V: Vengeance* (SMT5V), na versão de PC
(Steam). Página do mod: https://gamebanana.com/mods/528162
(versão de referência desta tradução: **Sp014**).

> Projeto de fã, sem fins lucrativos e sem qualquer afiliação com a
> Atlus, a SEGA ou o autor do mod. Veja [Créditos e aviso legal](#créditos-e-aviso-legal).

## Sumário

- [Motivação](#motivação)
- [O que está traduzido](#o-que-está-traduzido)
- [O que não está traduzido / fora de escopo](#o-que-não-está-traduzido--fora-de-escopo)
- [Compatibilidade: conflito com o guest.pak](#compatibilidade-conflito-com-o-guestpak)
- [Auditoria dos demônios novos (v8)](#auditoria-dos-demônios-novos-v8)
- [Correção de overflow dos perfis (v9/v10)](#correção-de-overflow-dos-perfis-v9v10)
- [Versão antiga do mod](#versão-antiga-do-mod)
- [Como funciona](#como-funciona)
- [Instalação (para quem só quer jogar)](#instalação-para-quem-só-quer-jogar)
- [Como gerar o pak a partir das fontes](#como-gerar-o-pak-a-partir-das-fontes)
- [Detalhes técnicos](#detalhes-técnicos)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Contribuindo](#contribuindo)
- [Créditos e aviso legal](#créditos-e-aviso-legal)

## Motivação

*Shin Megami Tensei V: Vengeance* já tem tradução oficial para português
brasileiro — o jogo inteiro pode ser jogado em pt-BR. O problema aparece
ao instalar o mod **Demon and Skill Expansion**: ele adiciona demônios,
skills e uma mecânica nova (Chain Effect), mas **não suporta pt-BR** —
os idiomas listados pelo autor são japonês, inglês, chinês simplificado
e tradicional, coreano, francês, italiano, alemão e espanhol. Na
prática, quem joga em português passa a ver os demônios novos, seus
perfis e suas skills em inglês (ou como placeholder), quebrando a
imersão bem no conteúdo que o mod adiciona.

A ideia deste projeto é simples: **traduzir só o conteúdo novo do mod**,
sem tocar em nada que já existe em português oficial. As tabelas de
texto da tradução são montadas sobre as tabelas oficiais pt do jogo
base, injetando apenas os textos novos já traduzidos. Assim, demônios e
skills nativos continuam exatamente como a Atlus os traduziu — nome,
história e tudo — e só o que o mod criou aparece traduzido por nós.

Para chegar lá, comparamos **todas as 37 tabelas** de texto do mod com a
pasta `BinTable` pt oficial inteira do jogo base (exportada via FModel):
o "buraco" de cada tabela é o texto que existe no mod e está
`NOT USED`/ausente no pt oficial. O inventário completo está em
[`inventario/INVENTARIO-2026-12-27.md`](inventario/INVENTARIO-2026-12-27.md).
A planilha-fonte do autor do mod (`SkillandChainEffectsdata`, com nomes
e descrições de skills e os efeitos em cadeia em chinês/inglês/japonês)
foi usada como referência de consulta para termos ambíguos.

## O que está traduzido

Estado atual: **v10, tradução completa das 21 tabelas com buraco,
validada em jogo** (o jogo abre, o save carrega e os textos novos
exibem em português), com correções de lore aplicadas após a auditoria
dos demônios novos contra a Megami Tensei Wiki (veja
[Auditoria dos demônios novos](#auditoria-dos-demônios-novos-v8)) e
com a quebra de linha dos perfis do compêndio corrigida (veja
[Correção de overflow dos perfis](#correção-de-overflow-dos-perfis-v9v10)).

| Tabela | O que foi traduzido |
| --- | --- |
| `CharacterName` | **290 nomes de demônios** que só existem no mod, injetados sem alterar nenhum nome nativo. |
| `DevilProfile` | **329 perfis** completos, com acentos (66 na primeira leva + 263 na leva final): demônios novos do mod e perfis reescritos pela mecânica **Chain Effect**, inclusive em demônios do jogo base. |
| `SkillName` | **441 nomes de skills**: 70 na v3 (outros 8 das Qadištu já tinham nome oficial em português — ex.: "Mandato das Qadištu" — e foram mantidos no oficial), 156 na v4 e 215 nas entradas anexadas do mod na v6. "Summon: X" virou "Invocar: X". |
| `SkillHelpMess` | **371 descrições de skills**, com as tags do jogo (`<skill_tgt>`, `<skill_elm 0>`, `<skill_minhit>`/`<skill_maxhit>`, `<skill_bst N>`) preservadas. |
| `LoadingMess` | **45 textos de tela de loading** com a lore dos demônios novos. |
| `DevilRace` | **7 raças novas**: Sagrado, Tenma, Onmyo, Invocador, Renomado, Bruxa e Ceifador (termos japoneses mantidos, como as raças nativas fazem). |
| `ItemName` / `ItemHelpMess` | **11 itens** (incluindo as essências no padrão nativo "Essência de X") e **3 descrições de item**. |
| `GardenSpeechMsg_*` (13 tabelas) | Falas de jardim dos demônios novos, reaproveitando a tradução oficial equivalente. |

Pontos importantes:

- **Texto nativo intacto.** A base de todas as tabelas é a oficial pt
  do jogo. A Grã-Pixie, por exemplo, continua "Grã-Pixie", com nome e
  história oficiais — nada volta para o inglês.
- **Acentos completos.** Os textos traduzidos não são encurtados nem
  perdem acento para caber no espaço original (veja
  [Detalhes técnicos](#detalhes-técnicos)).
- **Terminologia do jogo.** Sempre que o jogo base já tem um termo
  oficial em português, ele é reaproveitado em vez de inventarmos uma
  tradução paralela. Nomes próprios consagrados (Chaturbhuja, Mjolnir,
  Niflheim, Mantra etc.) foram mantidos como estão.

## O que não está traduzido / fora de escopo

Para ser transparente sobre o escopo:

- **20 das 37 tabelas do mod têm buraco zero** — missão, fala de NPC e
  navegador, tutorial e afins já são cobertos pelo português oficial do
  jogo base, então não entram no pak filho. A tabela numérica de
  ordenação alfabética (`DevilUIGraphicsLocalizedNameSortIdTable`)
  também fica de fora de propósito: usar a do mod quebraria a ordenação
  em português.
- **Textos fora das tabelas BinTable** (a parte de DLL/UE4SS do mod,
  imagens, ícones) não são alcançados por esta tradução, que é só de
  tabelas de texto.
- **Atualizações do mod** podem adicionar entradas novas ou mudar
  índices, o que exigiria refazer o inventário e a mescla. A referência
  atual é a versão **Sp014** do mod.

## Compatibilidade: conflito com o guest.pak

> **Aviso:** o **`guest.pak`** (outro mod) **conflita com o Demon
> Expansion** e derruba demônios novos para um template dummy em
> batalha: a **Holawaka** e a **Daphne**, por exemplo, aparecem com
> raça Divindade, nível 1, HP 48, nome exibido "Jack Frost" e sem
> opção de recrutamento — mesmo com o modelo correto. Não é defeito
> do mod pai nem desta tradução: ao remover o `guest.pak`, os
> encontros voltam ao normal (confirmado em jogo em 2026-12-27).
> Se um demônio novo aparecer assim, o primeiro passo é testar sem
> outros mods na pasta `~mods`.

A investigação completa do sintoma — que eliminou, com evidência,
nome, espaçamento, hash, label, idioma e tabela de encontro como
causa, e por isso apontou para um fator externo aos dados do mod —
está em [`holawaka-investigacao/RELATORIO.md`](holawaka-investigacao/RELATORIO.md),
com relatórios de apoio na mesma pasta.

## Auditoria dos demônios novos (v8)

A página do mod anuncia **155 novos demônios jogáveis**, mas esse
número não se reproduz das tabelas: cruzando a `CharacterName` do mod
com a oficial pt, há **290 slots que só existem no mod (286 nomes
únicos)** — o restante são variantes " A", duplicatas, protagonistas
humanos, crossovers, chefes e nativos reaproveitados. Auditamos os 290
contra a [Megami Tensei Wiki](https://megamitensei.fandom.com/wiki/Megami_Tensei_Wiki)
(existência/canon, grafia, raça canônica e perfil × lore). Resultado:
**241 perfis conferem** (em geral cópias de compêndios oficiais), 32
parciais, 1 trocado e 16 sem perfil/genéricos/não verificados.
Relatório completo, demônio a demônio, em
[`auditoria-155-demonios.md`](auditoria-155-demonios.md) e
[`auditoria-partes/`](auditoria-partes/).

Correções aplicadas na **v8** (só texto, sem inventar lore; fontes na
wiki, antes/depois em [`correcoes-v8.json`](correcoes-v8.json)):

- **Helel**: o perfil era o compêndio do Satan, palavra por palavra —
  substituído pelo perfil correto (forma angelical de Lúcifer).
- **Erros factuais**: Susano-o/Susano-o A (nascimento), Asahi (não é a
  protagonista de Apocalypse), Nanashi (parágrafos inventados
  removidos), Macha/Macha A (desfecho copiado da Nemhain),
  Taishakuten (perfil duplicado do Indra), Hiroko/Beth (perfil do
  Aleph), Wonder/Ren/Makoto (frase genérica), Akemi Nakajima e Ideo
  Hazama (enfeites não canônicos).
- **Grafias de nome**: Jack the Ripper, Frost Ace, Harihara,
  Vishnu-Flynn, Kikuri-Hime A.

O que ficou **sem corrigir, de propósito**: demônios sem perfil no mod
(Sheeva — criação do mod, sem canon —, Marici, Samyaza, Sobek, Kaiming
Shou, Pixie A, Angel) e perfis "???" (Lost Name, Tadano Hitonari)
continuam como o mod os fez; inventar lore não é papel da tradução. O
prefixo "Chain Effect:" em vários perfis é mecânica do mod e foi
mantido (traduzido como "Efeito em Cadeia:").


## Correção de overflow dos perfis (v9/v10)

Em jogo, os perfis traduzidos do compêndio vazavam para fora da caixa
de "História" — o parágrafo inteiro numa linha só, cortado na borda da
tela (ex.: Jack the Ripper, Remiel, Hathor, Sedna). A causa: **a caixa
do compêndio não quebra linha sozinha**; ela depende das quebras
explícitas (`\n`) do texto. Nos 314 perfis do pt oficial, todos têm
`\n` explícito e linhas de até 40 caracteres (99% com até 34). As
nossas traduções tinham parágrafos inteiros numa linha só, a maior com
660 caracteres.

- **v9** ([`build_final_v9.py`](build_final_v9.py)): todo segmento
  acima de 40 caracteres (o máximo do pt oficial) foi requebrado em
  linhas de até 34, sem mudar o texto além das quebras e dos espaços
  junto a elas. **258 perfis** corrigidos na Sp014 e **126** na versão
  antiga (gerando a `final-antiga-v2/`). Só a `DevilProfile` muda.
- **v10** ([`build_final_v10.py`](build_final_v10.py)): a v9 ficou 99%
  certa em jogo, mas alguns perfis ainda escapavam pouca coisa — a
  fonte é proporcional, então contar caracteres não basta (linha com
  letras largas escapa mesmo curta). A v10 requebra cada parágrafo dos
  perfis traduzidos por **largura real medida** (métricas de fonte,
  em em), com teto de **17,6 em e no máximo 34 caracteres** por linha
  — margem abaixo da menor largura que escapou em jogo. **157 perfis**
  ajustados na Sp014 e **51** na versão antiga (gerando a
  `final-antiga-v3/`, que é a build atual da antiga e substitui a
  `final-antiga/` e a `final-antiga-v2/`). Validada em jogo.
- Perfis nativos não foram tocados: ficam byte a byte como a Atlus os
  fez — inclusive o do **Koppa Tengu**, que escapa da caixa até no
  português oficial.
- As outras tabelas de texto longo foram conferidas e não precisaram
  de correção: `SkillHelpMess`/`ItemHelpMess` não usam `\n` nem no
  oficial (a UI delas quebra sozinha) e `LoadingMess`/`GardenSpeech`
  já estavam dentro do padrão oficial.

Metadados de cada geração em
[`final-v9/build-info-v9.json`](final-v9/build-info-v9.json),
[`final-v10/build-info-v10.json`](final-v10/build-info-v10.json),
[`final-antiga-v2/build-info-antiga-v2.json`](final-antiga-v2/build-info-antiga-v2.json)
e
[`final-antiga-v3/build-info-antiga-v3.json`](final-antiga-v3/build-info-antiga-v3.json).

## Versão antiga do mod

Além da tradução da versão atual (Sp014), este repositório também
traz a tradução completa para uma **versão antiga do mod** (pak de
~1,15 GB, de 2025-03-09), gerada por
[`build_final_antiga.py`](build_final_antiga.py) a partir de
[`traducoes-antiga.json`](traducoes-antiga.json) — e depois passou
pelas mesmas correções de overflow da Sp014: a build atual da antiga
é a **`final-antiga-v3/`** (metadados em
[`final-antiga-v3/build-info-antiga-v3.json`](final-antiga-v3/build-info-antiga-v3.json)),
que substitui a `final-antiga/` original e a `final-antiga-v2/`
intermediária; veja
[Correção de overflow dos perfis](#correção-de-overflow-dos-perfis-v9v10)
e o inventário de conteúdo em
[`inventario-versao-antiga.md`](inventario-versao-antiga.md).

Essa versão já é um mod substancial, não um vanilla disfarçado:

- **134 demônios novos** (131 nomes únicos) — Dante, Bayonetta,
  Raidou, Krishna, Cthulhu, Izanami, Helel, Tao, Yoko, Ren, Makoto,
  Shiva, Vishnu, Metatron, Elizabeth, Margaret, os heróis de
  SMT I/II etc. O bloco de 156 demônios que a Sp014 adicionou depois
  (índices ~958–1134, onde moram Holawaka e Daphne) não existe nela.
- **145 skills novas** dentro das 950 entradas da tabela vanilla
  (Morning Star, Mantra, Niflheim, Armageddon, Showtime…), sem a
  expansão anexada de 1.050 entradas da Sp014.
- **Encontros alterados de verdade**: 26 demônios novos como símbolo
  no mapa e 32 em parties de batalha.
- 6 das 7 raças novas (só falta Ceifador/Reaper), 8 essências e as
  13 tabelas de falas de jardim. Sem Chain Effects e sem a maioria
  dos textos de loading novos.

A tradução da antiga reaproveita a v8 com recortes, em **20 tabelas**
(sem `ItemHelpMess`, que a antiga não tem):

- Só os 134 demônios dela são injetados; o bloco 958+ fica
  `NOT USED`, como na antiga. As correções de lore da v8 que caem
  nessa versão (Helel etc.) foram mantidas.
- Skills só nos índices 0–949, sem entradas anexadas; 18 nomes e 61
  descrições que diferem da Sp014 foram traduzidos novos.
- As essências têm donos diferentes nessa versão: **Essência de
  Dante**, **de Tiamat** e **de Helel** (na Sp014, os mesmos slots
  são de Huangdi, Albion e Pangu).
- Dois slots têm dono diferente da Sp014: **Yu Narukami** (420) e
  **Gorgon** (545), já corrigidos.
- Os 36 perfis nativos que a v8 sobrescreve com Chain Effect voltam
  ao português oficial — zero "Efeito em Cadeia" nessa build.

Para usar, o pak pai em `~mods` precisa ser o da **versão antiga**;
o filho gerado para ela não faz sentido sobre a Sp014, e vice-versa.

## Como funciona

A tradução usa uma arquitetura **pai/filho** de paks, para não
redistribuir nem modificar o mod original:

- **Pai:** o `Demon Expansion.pak` original do mod (~3,2 GB), intocado,
  instalado normalmente.
- **Filho:** o `zzDemonExpansion.pt-br_P.pak` (poucos MB), contendo
  **só as 21 tabelas de texto** traduzidas/mescladas.

Detalhes que fazem isso funcionar:

- O jogo carrega os textos em português da pasta `L10N\pt` — **não**
  `L10N\pt-BR`. É dentro de `pt` que as tabelas do pak filho ficam, nos
  mesmos caminhos relativos das originais, sobrescrevendo apenas elas.
- O nome do pak filho começa com `zz` e termina com `_P` para garantir
  que ele carregue **depois** do pak pai na ordem de carregamento do
  jogo. Se carregasse antes, o mod sobrescreveria a tradução.
- Sem o pak pai presente, o filho sozinho não funciona — ele não contém
  o mod, só os textos.

## Instalação (para quem só quer jogar)

**Baixe o pak pronto na página de
[Releases](https://github.com/vagnerbarbosa/smtv-demons-expansion-pack-pt-br/releases)**
deste repositório — o arquivo é o `zzDemonExpansion.pt-br_P.pak`
(~6 MB), validado em jogo. As notas de cada release trazem tamanho e
hashes (MD5/SHA-256) para conferência; as da v1.0.0 estão em
[`RELEASE-v1.0.0.md`](RELEASE-v1.0.0.md).

Pré-requisitos:

1. *Shin Megami Tensei V: Vengeance* instalado (PC/Steam), com o idioma
   do jogo em **português**.
2. O mod **Demon and Skill Expansion** (Sp014) instalado e funcionando —
   ou seja, o `Demon Expansion.pak` já presente na pasta de mods do jogo.

Com o pak filho em mãos, a instalação é só copiar um arquivo:

1. Coloque o `zzDemonExpansion.pt-br_P.pak` na pasta
   `<SMT5V>\Project\Content\Paks\~mods`, ao lado do
   `Demon Expansion.pak`.
2. Abra o jogo. Os textos traduzidos já devem aparecer em português, e
   o restante continua no português oficial.

Para remover a tradução, basta apagar o `zzDemonExpansion.pt-br_P.pak`
da pasta `~mods`. Nada do jogo ou do mod é alterado.

> **Nota:** o pak pronto fica **só como asset da release**, não no
> código do repositório — os binários são derivados de arquivos do jogo
> e do mod. O repo versiona as **fontes** da tradução (textos, scripts e
> documentação); quem preferir pode gerar o pak seguindo a seção
> seguinte.

## Como gerar o pak a partir das fontes

Você vai precisar de:

- **FModel** — para exportar as tabelas oficiais pt do jogo base.
- **UnrealPak** — para empacotar as tabelas geradas no pak filho.
- **Python 3** — para rodar os scripts de mescla.

A geração é uma cadeia de versões (v3 → v4 → v5 → v6 → v7 → v8 → v9 → v10), cada script
partindo das tabelas geradas pela versão anterior. Nenhum binário do
jogo ou do mod está neste repositório, por serem arquivos de terceiros —
você os extrai da sua própria instalação:

1. **Exporte as tabelas oficiais pt** do jogo base com o FModel
   (botão direito na pasta → *Export Folder* → *Raw Data*), a partir de
   `Project/Content/L10N/pt/Blueprints/Gamedata/BinTable/`, e guarde-as
   numa pasta `oficial-pt/`, ao lado dos scripts.
2. **Separe as tabelas em inglês do mod** (`L10N/en/...` do pak do mod)
   numa pasta `mod-en/`. Os caminhos exatos que cada script espera estão
   no cabeçalho e no corpo dele.
3. **Rode os scripts em ordem**, gerando `final-v3/` até `final-v10/`:

   ```text
   python build_final_v3.py
   python build_final_v4.py
   python build_final_v5.py
   python build_final_v6.py
   python build_final_v7.py
   python build_final_v8.py
   python build_final_v9.py
   python build_final_v10.py
   ```

   Cada script valida a própria saída (re-extração, tamanhos, zero
   `NOT USED` onde o mod tem texto, textos nativos intactos) e grava um
   `build-info-vX.json` com os metadados da geração. O v7 corrige os
   índices FName das entradas anexadas (veja
   [Detalhes técnicos](#detalhes-técnicos)) — não pule ele. O v8 aplica
   as correções de lore da auditoria (`correcoes-v8.json`) sobre a v7.
   O v9 e o v10 corrigem a quebra de linha dos perfis do compêndio
   (veja [Correção de overflow dos perfis](#correção-de-overflow-dos-perfis-v9v10));
   o v9 também gera a `final-antiga-v2/` e o v10, a
   `final-antiga-v3/` a partir da tradução da versão antiga.
4. **Monte a estrutura do pak** com as 21 tabelas de `final-v10/`
   (`.uexp` + `.uasset` de cada uma), respeitando os caminhos originais:

   ```text
   Project\Content\L10N\pt\Blueprints\Gamedata\BinTable\
   ├── Battle\Skill\SkillName, SkillHelpMess
   ├── Camp\Status\DevilProfile
   ├── Common\CharacterName, DevilRace, LoadingMess
   ├── Garden\SpeechType\GardenSpeechMsg_* (13 tabelas)
   └── Item\ItemName, ItemHelpMess
   ```

5. **Empacote com o UnrealPak**, gerando o pak filho direto na pasta de
   mods do jogo (comando também em
   [`comando-teste.txt`](comando-teste.txt), com placeholders):

   ```text
   cd <pasta-do-UnrealPak>
   .\UnrealPak.exe "<SMT5V>\Project\Content\Paks\~mods\zzDemonExpansion.pt-br_P.pak" -create="<pasta-do-UnrealPak>\teste-response.txt"
   ```

   O arquivo de resposta (`teste-response.txt`) aponta para a pasta com
   a estrutura do passo 4. Note que o `-create` precisa do caminho
   completo do arquivo de resposta; só o nome não funciona.

## Detalhes técnicos

Resumo do que foi descoberto mexendo nas tabelas — o relato completo,
com o histórico de testes em jogo, está em
[`FORMATO-E-REINJECAO.md`](FORMATO-E-REINJECAO.md).

- As tabelas de texto são arquivos BinTable (`.uasset`/`.uexp`) com
  entradas no formato FString do Unreal: um hash de 32 caracteres
  seguido do texto. Texto com acento é gravado em UTF-16LE (comprimento
  negativo); sem acento, em ANSI/ASCII.
- **Primeira causa raiz** ("Corrupt data found" e crash nas primeiras
  tentativas): cada entrada carrega um campo `Size` nas suas
  FPropertyTags serializadas, em `offset_hash-31`, sempre igual a
  `55 + payload do texto`. Mudar o comprimento de um texto sem atualizar
  esse `Size` dessincroniza o parser do jogo. Não era o tamanho total
  do arquivo, nem os acentos.
- Com o `Size` atualizado por entrada (e os tamanhos do cabeçalho e do
  `.uasset` ajustados), os textos traduzidos podem ter **comprimento
  livre** — completos e com acentos. Validado em jogo.
- Tabelas em que o mod tem mais entradas que o pt oficial (ex.:
  `SkillName` e `SkillHelpMess`, 950 no oficial contra 2000 no mod;
  `DevilRace`, 50 contra 54) têm as entradas extras **anexadas** a
  partir da tabela do mod, com a contagem de entradas do cabeçalho
  (int32 no offset 33) atualizada.
- **Segunda causa raiz** (crash da v6 ao abrir o jogo): os prefixos das
  entradas anexadas contêm índices **FName** que apontam para o name map
  do `.uasset` **em inglês** do mod, mas o pak filho usa o `.uasset`
  **pt oficial**, cujo name map é menor. Índice fora do mapa na carga
  da tabela = crash. A v7 remapeia esses índices para o name map pt
  (na `SkillHelpMess`, −1050 nos FName de propriedade e labels para um
  nome genérico existente; na `DevilRace`, labels das raças anexadas
  idem) e valida que **todo FName de todas as 21 tabelas** está dentro
  do name map pt correspondente.
- Os hashes das entradas diferem entre idiomas e não são validados
  contra o texto; a mescla mantém o hash da tabela base de cada
  entrada.

## Estrutura do repositório

| Arquivo/pasta | O que é |
| --- | --- |
| `README.md` | Este documento. |
| `FORMATO-E-REINJECAO.md` | Formato das tabelas BinTable, causas raiz dos erros (Size por entrada; FName/name map), técnicas por versão e resultados dos testes em jogo. |
| `inventario/` | Inventário completo das 37 tabelas do mod vs. pt oficial (`INVENTARIO-2026-12-27.md`) e o parser usado (`parse_tabela.py`). |
| `extraido/` | Textos extraídos das tabelas em inglês do mod, em JSON (`CharacterName`, `DevilProfile`, `SkillName`). |
| `traducao-lote1.json` / `traducao-lote2.json` | Primeiros lotes: 66 perfis, nomes de demônios e de skills (v3). |
| `traducao-skills-v4.json` | 156 nomes de skills traduzidos na v4. |
| `traducoes-v6/` | Traduções da leva final (v6): 263 perfis em 6 lotes, 215 nomes de skills, 371 descrições, loading e jardim. |
| `skills-duvidosas.json` | As 88 skills que na v3 ainda não estavam identificadas (índices 1080–1179); foram resolvidas na leva final e o arquivo fica como registro. |
| `build_final_v2.py` | Gerador da v2 (slot exato sobre as tabelas inglesas do mod). Referência histórica. |
| `build_final_v3.py` … `build_final_v10.py` | Cadeia de geração atual: v3 mescla sobre o pt oficial; v4 fecha o buraco de nomes/skills/perfis; v5 adiciona raças e itens; v6 traduz o restante (21 tabelas); v7 corrige os FName das entradas anexadas; v8 aplica as correções de lore da auditoria; v9/v10 corrigem a quebra de linha dos perfis do compêndio (overflow). |
| `correcoes-v8.json` | Antes/depois das correções de texto da v8 (15 perfis, 5 nomes). |
| `auditoria-155-demonios.md` / `auditoria-partes/` | Auditoria dos 290 slots mod-only contra a Megami Tensei Wiki, demônio a demônio. |
| `final-v3/` … `final-v10/` | Só os `build-info-vX.json` (metadados de cada geração). As tabelas binárias geradas não são versionadas. |
| `build_final_antiga.py` / `traducoes-antiga.json` | Gerador e textos da tradução para a versão antiga do mod (134 demônios, 145 skills, 20 tabelas). |
| `final-antiga/` … `final-antiga-v3/` | Só os `build-info-antiga*.json` (metadados das gerações para a versão antiga; a atual é a v3, com a correção de overflow). |
| `inventario-versao-antiga.md` | Inventário de conteúdo da versão antiga vs. Sp014 e vs. vanilla. |
| `holawaka-investigacao/` | Investigação do sintoma "demônio novo vira template dummy", cuja causa final foi o conflito com o `guest.pak` (veja [Compatibilidade](#compatibilidade-conflito-com-o-guestpak)). |
| `comando-teste.txt` | Comando de empacotamento com o UnrealPak, com placeholders genéricos. |

## Contribuindo

Correções de tradução e atualização para novas versões do mod são
bem-vindas:

- Achou um erro ou tem uma sugestão? Abra uma **issue** descrevendo o
  texto atual, onde ele aparece no jogo e a sugestão.
- Quer mandar a correção direto? Abra um **pull request** a partir de
  uma branch própria — nada vai direto para a `main`.
- Ao traduzir, reaproveite a terminologia oficial do jogo em português
  sempre que ela existir, e mantenha os textos dos perfis em linhas
  curtas, como no original, para não estourar o layout do menu.

## Créditos e aviso legal

- *Shin Megami Tensei V: Vengeance*, seus textos e a tradução oficial
  para português são propriedade da **Atlus** / **SEGA**.
- O mod **Demons expansion pack** (Demon and Skill Expansion) e seus
  textos originais são de **CC Sims**:
  https://gamebanana.com/mods/528162
- Esta é uma **tradução de fã, sem fins lucrativos e sem afiliação**
  com a Atlus, a SEGA ou o autor do mod. O repositório não distribui o
  jogo nem o mod — apenas os textos traduzidos, os scripts de mescla e a
  documentação do processo.
- Se você é detentor de direitos sobre qualquer material aqui e quer
  que ele seja removido, abra uma issue ou entre em contato: o pedido
  será atendido.
